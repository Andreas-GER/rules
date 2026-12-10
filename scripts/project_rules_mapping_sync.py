"""End-to-end mapped synchronization; all validation precedes writes."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Callable

from project_rules_mapping import (
    MappingError, classify_adoption, load_mapping_document,
    resolve_destination, validate_relative_path, validate_source_scope,
)

def run_mapped(args: Any, *, root: Path, default_branch: str, commit_sha: str,
               source_paths: list[str], fetch_raw: Callable[[str, str, int], str],
               safe_destination: Callable[[Path, str], Path],
               atomic_write: Callable[[Path, str], None],
               utc_now: Callable[[], str], repository_url: str,
               lock_path: str, snapshot_root: str, is_managed_source_path: Callable[[str], bool],
               sync_error: type[Exception]) -> int:
    mapping_path = Path(args.mapping_file).expanduser()
    if not mapping_path.is_absolute():
        mapping_path = root / mapping_path
    try:
        if mapping_path.is_symlink():
            raise MappingError("mapping file must not be a symbolic link")
        mapping_path = mapping_path.resolve(strict=True)
        mapping_path.relative_to(root.resolve())
        mapping_text = mapping_path.read_text(encoding="utf-8")
        mapping = load_mapping_document(mapping_text)
        validate_source_scope(mapping, is_managed_source_path)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        raise sync_error(f"Cannot load mapping file safely: {exc}") from exc

    source_set = set(source_paths)
    try:
        mapping_rel = mapping_path.relative_to(root.resolve()).as_posix()
    except ValueError as exc:
        raise sync_error("Mapping file must be inside the project root.") from exc
    def checked_destination(relative: str) -> Path:
        try:
            return resolve_destination(root, relative)
        except MappingError as exc:
            raise sync_error(str(exc)) from exc
    lock_file = safe_destination(root, lock_path)
    if mapping_rel.casefold() == lock_path.casefold() or Path(mapping_rel).name.casefold() in {"agents.md", "gemini.md", "claude.md", "copilot-instructions.md"}:
        raise sync_error("Mapping file cannot be the lock manifest or root AGENTS.md.")
    destinations = list(mapping.values())
    for i, dest in enumerate(destinations):
        for other in destinations[i + 1:]:
            folded, other_folded = dest.casefold(), other.casefold()
            if folded.startswith(other_folded + "/") or other_folded.startswith(folded + "/"):
                raise sync_error(f"File/directory destination collision: {dest} and {other}")
        folded_dest, folded_mapping = dest.casefold(), mapping_rel.casefold()
        if folded_dest == folded_mapping or folded_dest.startswith(folded_mapping + "/") or folded_mapping.startswith(folded_dest + "/"):
            raise sync_error(f"Mapping file collides with mapped destination: {dest}")
        folded_lock = lock_path.casefold()
        if folded_dest == folded_lock or folded_dest.startswith(folded_lock + "/") or folded_lock.startswith(folded_dest + "/"):
            raise sync_error(f"Mapped destination collides with lock manifest: {dest}")

    # Preserve the inventory of an earlier snapshot when switching to mapped mode.
    # This is provenance only: mapped synchronization does not manage or delete those files.
    legacy_snapshot = None
    converting_snapshot = False

    # Existing lock formats remain readable: absent layout means legacy snapshot mode.
    old_lock = None
    if lock_file.exists():
        try:
            old_lock = json.loads(lock_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise sync_error(f"Cannot read existing lock file: {exc}") from exc
        if not isinstance(old_lock, dict) or not isinstance(old_lock.get("rules_source"), dict) or old_lock["rules_source"].get("repository") != repository_url:
            raise sync_error("Existing lock is invalid or belongs to another rules repository.")
        snapshot = old_lock.get("snapshot")
        if not isinstance(snapshot, dict):
            raise sync_error("Existing lock has no valid snapshot metadata.")
        layout = snapshot.get("layout", "snapshot")
        if layout not in ("snapshot", "mapped"):
            raise sync_error(f"Unsupported existing lock layout: {layout}")
        if layout == "mapped":
            if snapshot.get("mapping_file") != mapping_rel:
                raise sync_error("Mapping file path differs from the path recorded in the existing lock.")
            legacy_snapshot = snapshot.get("legacy_snapshot")
        else:
            converting_snapshot = True
            print("NOTICE: converting an existing snapshot lock to mapped mode; no snapshot files will be deleted.")
            legacy_files = snapshot.get("files", [])
            if not isinstance(legacy_files, list):
                raise sync_error("Existing snapshot lock has no valid files inventory.")
            for item in legacy_files:
                if (not isinstance(item, dict)
                        or not all(isinstance(item.get(key), str) and item.get(key)
                                   for key in ("source_path", "local_path", "sha256"))
                        or len(item["sha256"]) != 64
                        or any(char not in "0123456789abcdef" for char in item["sha256"])):
                    raise sync_error("Existing snapshot lock contains an invalid file inventory entry.")
            legacy_snapshot = {
                "source_commit": old_lock["rules_source"].get("commit"),
                "path": snapshot.get("path", snapshot_root + "/"),
                "files": legacy_files,
                "preserved_at": utc_now(),
            }

    previous: dict[str, dict[str, str]] = {}
    previous_destinations: set[str] = set()
    previous_folded_destinations: set[str] = set()
    if old_lock and old_lock.get("snapshot", {}).get("layout") == "mapped":
        old_files = old_lock["snapshot"].get("files")
        if not isinstance(old_files, list):
            raise sync_error("Existing mapped lock has no valid files list.")
        for item in old_files:
            if not isinstance(item, dict):
                raise sync_error("Existing mapped lock contains an invalid file entry.")
            src, local, digest = item.get("source_path"), item.get("local_path"), item.get("sha256")
            if not all(isinstance(v, str) and v for v in (src, local, digest)):
                raise sync_error("Existing mapped lock entry is incomplete.")
            if src in previous or len(digest) != 64 or any(c not in "0123456789abcdef" for c in digest):
                raise sync_error(f"Invalid or duplicate previous lock entry: {src}")
            try:
                validate_relative_path(src, label="locked source path")
                validate_source_scope({src: local}, is_managed_source_path)
                validate_relative_path(local, label="locked destination path")
            except MappingError as exc:
                raise sync_error(f"Unsafe previous lock entry: {src}: {exc}") from exc
            if local in previous_destinations or local.casefold() in previous_folded_destinations:
                raise sync_error(f"Duplicate or case-insensitive duplicate destination in previous mapped lock: {local}")
            for other in previous_destinations:
                folded, other_folded = local.casefold(), other.casefold()
                if folded.startswith(other_folded + "/") or other_folded.startswith(folded + "/"):
                    raise sync_error(f"File/directory collision in previous mapped lock: {local} and {other}")
            previous_destinations.add(local)
            previous_folded_destinations.add(local.casefold())
            previous[src] = item

    unknown = sorted(source for source in mapping if source not in source_set and source not in previous)
    if unknown:
        raise sync_error("Mapping references source files absent from this revision and previous lock: " + ", ".join(unknown))
    active_mapping = {source: destination for source, destination in mapping.items() if source in source_set}
    stale_sources = set(previous) - set(active_mapping)
    for active_source, active_destination in active_mapping.items():
        active_folded = active_destination.casefold()
        for stale_source in stale_sources:
            stale_destination = previous[stale_source]["local_path"]
            stale_folded = stale_destination.casefold()
            if (active_folded == stale_folded or active_folded.startswith(stale_folded + "/")
                    or stale_folded.startswith(active_folded + "/")):
                raise sync_error(
                    f"Active mapping {active_source} -> {active_destination} collides with "
                    f"retained stale mapping {stale_source} -> {stale_destination}."
                )

    mapping_digest = hashlib.sha256(mapping_text.encode("utf-8")).hexdigest()
    previous_mapping_digest = old_lock.get("snapshot", {}).get("mapping_sha256") if old_lock else None
    mapping_changed = bool(old_lock and old_lock.get("snapshot", {}).get("layout") == "mapped" and previous_mapping_digest != mapping_digest)
    fetched: dict[str, str] = {}
    entries: list[dict[str, str]] = []
    changes: list[tuple[str, str, str]] = []
    conflicts: list[str] = []
    for source, destination_rel in sorted(active_mapping.items()):
        destination = checked_destination(destination_rel)
        content = fetch_raw(source, commit_sha, args.timeout)
        digest = hashlib.sha256(content.encode("utf-8")).hexdigest()
        current = None
        if destination.exists():
            if not destination.is_file():
                conflicts.append(f"{destination_rel} (destination is not a regular file)")
                continue
            try:
                current = destination.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                conflicts.append(f"{destination_rel} (cannot read as UTF-8 text)")
                continue
        old = previous.get(source)
        previous_hash = old.get("sha256") if old and old.get("local_path") == destination_rel else None
        state = classify_adoption(current, content, previous_hash, lambda value: hashlib.sha256(value.encode("utf-8")).hexdigest())
        if old and old.get("local_path") != destination_rel:
            conflicts.append(f"{source} (destination changed from {old.get('local_path')} to {destination_rel}; manual migration required)")
            continue
        if state == "CONFLICT":
            conflicts.append(f"{destination_rel} (local file differs from upstream and its previous managed hash)")
        else:
            changes.append((state, source, destination_rel))
            fetched[destination_rel] = content
            entries.append({"source_path": source, "local_path": destination_rel, "sha256": digest})

    if conflicts:
        print("CONFLICTS — no files were written:")
        for item in conflicts:
            print("  - " + item)
        return 2

    # Keep removed upstream entries in the lock so retained local files remain
    # traceable and can be reviewed again on later runs. Never prune them here.
    stale = sorted(set(previous) - set(active_mapping))
    entries.extend(previous[source] for source in stale)

    now = utc_now()
    old_source = (old_lock or {}).get("rules_source", {})
    same_revision = old_source.get("commit") == commit_sha
    lock = {
        "schema_version": "1.0.0",
        "rules_source": {
            "repository": repository_url,
            "default_branch_at_adoption": old_source.get("default_branch_at_adoption", default_branch),
            "default_branch_at_last_update": default_branch,
            "commit": commit_sha,
            "adopted_at": old_source.get("adopted_at", now),
            "updated_at": old_source.get("updated_at", old_source.get("adopted_at", now)) if same_revision else now,
        },
        "snapshot": {
            "path": snapshot_root + "/",
            "preserve_source_directory_structure": False,
            "managed": True,
            "layout": "mapped",
            "mapping_file": mapping_rel,
            "mapping_sha256": mapping_digest,
            "include_paths": ["README.md", "docs/ai/", "docs/adoption/", "templates/adoption/", "docs/governance/", "docs/architecture/", "docs/testing/", "schemas/", "catalogue/", "scripts/", "tests/"],
            "excluded_paths": ["AGENTS.md"],
            "files": entries,
            **({"legacy_snapshot": legacy_snapshot} if legacy_snapshot is not None else {}),
        },
        "update_policy": {
            "review_required": True, "auto_merge": False,
            "overwrite_project_instructions": False, "overwrite_local_modifications": False,
        },
    }

    print(f"Rules source: {repository_url}\nDefault branch observed: {default_branch}\nPinned commit: {commit_sha}")
    print(f"Mapping: {mapping_rel} (SHA-256 {mapping_digest})")
    if mapping_changed:
        print("MAPPING CHANGED: the mapping file differs from the last applied lock; review and apply to update its recorded hash.")
    for state, source, dest in changes:
        action = {"ADOPT": "ADOPT", "SAME": "OK", "UPDATE": "UPDATE"}[state]
        print(f"{action:6} {source} -> {dest}")
    if stale:
        print("STALE MAPPINGS — retained; review manually (nothing is deleted):")
        for source in stale:
            print(f"  - {source} -> {previous[source]['local_path']}")
    if not args.apply:
        print("\nCHECK ONLY: no files were written. Re-run with --apply to apply mapped changes.")
        return 1 if any(s != "SAME" for s, _, _ in changes) or stale or mapping_changed or converting_snapshot or not lock_file.exists() else 0

    # Stage content and validate every destination before the first write.
    for dest in fetched:
        checked_destination(dest)
    for dest, content in fetched.items():
        target = checked_destination(dest)
        if not target.exists() or hashlib.sha256(target.read_text(encoding="utf-8").encode("utf-8")).hexdigest() != hashlib.sha256(content.encode("utf-8")).hexdigest():
            atomic_write(target, content)
    atomic_write(lock_file, json.dumps(lock, ensure_ascii=False, indent=2) + "\n")
    print("\nAPPLIED: mapped files and lock manifest written. No files were deleted; no Git commit, push, merge or deployment was performed.")
    return 0
