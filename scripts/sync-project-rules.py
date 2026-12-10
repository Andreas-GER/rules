#!/usr/bin/env python3
"""Safely bootstrap or update a project's pinned snapshot of Andreas-GER/rules.

Default behavior is check-only. Pass --apply to write files. The script never
overwrites an existing root AGENTS.md, project overrides, or locally modified
managed snapshot files. It never deletes files or commits/pushes changes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any

OWNER = "Andreas-GER"
REPOSITORY = "rules"
REPOSITORY_URL = f"https://github.com/{OWNER}/{REPOSITORY}"
API_ROOT = f"https://api.github.com/repos/{OWNER}/{REPOSITORY}"
SNAPSHOT_ROOT = PurePosixPath("docs/project-rules/UNIVERSAL")
LOCK_PATH = Path("docs/project-rules/PROJECT-RULES-LOCK.json")
BOOTSTRAP_FILES = {
    "AGENTS.md": "templates/adoption/AGENTS.md",
    "docs/project-rules/README.md": "templates/adoption/PROJECT-RULES-README.template.md",
    "docs/project-rules/OVERRIDES.md": "templates/adoption/OVERRIDES.template.md",
}
INCLUDE_PREFIXES = (
    "docs/ai/",
    "docs/adoption/",
    "templates/adoption/",
    "docs/governance/",
    "docs/architecture/",
    "docs/testing/",
    "schemas/",
    "catalogue/",
    "scripts/",
    "tests/",
)
INCLUDE_EXACT = {"README.md"}
USER_AGENT = "project-rules-sync/1.0"


class SyncError(Exception):
    """Expected, actionable synchronization error."""


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def is_managed_source_path(path: str) -> bool:
    return path in INCLUDE_EXACT or any(path.startswith(prefix) for prefix in INCLUDE_PREFIXES)


def safe_relative_path(path: str) -> PurePosixPath:
    """Validate a GitHub tree path before mapping it into the local project."""
    if not path or "\\" in path or "\x00" in path or ":" in path:
        raise SyncError(f"Unsafe source path: {path!r}")
    candidate = PurePosixPath(path)
    if candidate.is_absolute() or not candidate.parts or any(part in ("", ".", "..") for part in candidate.parts):
        raise SyncError(f"Unsafe source path: {path!r}")
    return candidate


def safe_destination(root: Path, relative: str) -> Path:
    rel = safe_relative_path(relative)
    root_resolved = root.resolve()
    target = root_resolved
    for part in rel.parts:
        target = target / part
        if target.is_symlink():
            raise SyncError(f"Refusing to follow a symbolic link in managed path: {relative}")
    # Resolve the final path and ensure it remains inside the project root.
    target_resolved = target.resolve()
    try:
        target_resolved.relative_to(root_resolved)
    except ValueError as exc:
        raise SyncError(f"Destination escapes project root: {relative}") from exc
    return target_resolved


def request_bytes(url: str, timeout: int) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/vnd.github+json",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise SyncError(f"HTTP {exc.code} for {url}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError) as exc:
        raise SyncError(f"Network error for {url}: {exc}") from exc


def request_json(url: str, timeout: int) -> dict[str, Any]:
    try:
        return json.loads(request_bytes(url, timeout).decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SyncError(f"Invalid JSON response from {url}: {exc}") from exc


def resolve_source(ref: str | None, timeout: int) -> tuple[str, str, list[str]]:
    metadata = request_json(API_ROOT, timeout)
    default_branch = metadata.get("default_branch")
    if not isinstance(default_branch, str) or not default_branch:
        raise SyncError("GitHub repository metadata did not provide a default branch.")
    selected_ref = ref or default_branch
    encoded_ref = urllib.parse.quote(selected_ref, safe="")
    commit_data = request_json(f"{API_ROOT}/commits/{encoded_ref}", timeout)
    commit_sha = commit_data.get("sha")
    if not isinstance(commit_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", commit_sha):
        raise SyncError("Could not resolve the selected rules ref to an immutable commit SHA.")
    tree_data = request_json(f"{API_ROOT}/git/trees/{commit_sha}?recursive=1", timeout)
    if tree_data.get("truncated"):
        raise SyncError("GitHub returned a truncated repository tree; refusing an incomplete snapshot.")
    entries = tree_data.get("tree", [])
    source_paths = sorted(
        entry["path"]
        for entry in entries
        if entry.get("type") == "blob"
        and isinstance(entry.get("path"), str)
        and is_managed_source_path(entry["path"])
    )
    if not source_paths:
        raise SyncError("No eligible rules files were found in the selected source revision.")
    for path in source_paths:
        safe_relative_path(path)
    return default_branch, commit_sha, source_paths


def fetch_raw(path: str, commit_sha: str, timeout: int) -> str:
    encoded_path = urllib.parse.quote(path, safe="/")
    url = f"https://raw.githubusercontent.com/{OWNER}/{REPOSITORY}/{commit_sha}/{encoded_path}"
    try:
        return request_bytes(url, timeout).decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SyncError(f"Rules file is not UTF-8 text: {path}") from exc


def load_lock(root: Path) -> dict[str, Any] | None:
    lock_file = safe_destination(root, LOCK_PATH.as_posix())
    if not lock_file.exists():
        return None
    try:
        data = json.loads(lock_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SyncError(f"Cannot read existing lock file {lock_file}: {exc}") from exc
    if not isinstance(data, dict):
        raise SyncError("Existing lock file root must be a JSON object.")
    source = data.get("rules_source", {})
    if not isinstance(source, dict):
        raise SyncError("Existing lock file has invalid rules_source metadata.")
    snapshot = data.get("snapshot")
    if not isinstance(snapshot, dict):
        raise SyncError("Existing lock file has invalid snapshot metadata.")
    if snapshot.get("layout", "snapshot") == "mapped":
        raise SyncError("The existing lock uses mapped mode; rerun with --mapping-file pointing to the recorded mapping.")
    if source.get("repository") != REPOSITORY_URL:
        raise SyncError("Existing lock file points to a different rules repository.")
    if snapshot.get("path") != SNAPSHOT_ROOT.as_posix() + "/":
        raise SyncError("Existing lock file uses an unexpected snapshot path.")
    commit = source.get("commit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise SyncError("Existing lock file has no valid immutable 40-character source commit.")
    files = data.get("snapshot", {}).get("files")
    if not isinstance(files, list):
        raise SyncError("Existing lock file has no valid snapshot.files list.")
    return data


def classify_local_file(local_file: Path, new_digest: str, old_entry: dict[str, Any] | None) -> str:
    """Return ADD, SAME, UPDATE or CONFLICT without modifying the file."""
    if not local_file.exists():
        return "ADD"
    if not local_file.is_file():
        return "CONFLICT"
    try:
        current_digest = sha256_text(local_file.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError):
        return "CONFLICT"
    if current_digest == new_digest:
        return "SAME"
    if old_entry is not None and current_digest == old_entry.get("sha256"):
        return "UPDATE"
    return "CONFLICT"


def old_file_index(lock: dict[str, Any] | None) -> dict[str, dict[str, Any]]:
    if not lock:
        return {}
    result: dict[str, dict[str, Any]] = {}
    for item in lock.get("snapshot", {}).get("files", []):
        if not isinstance(item, dict):
            raise SyncError("Existing lock file contains an invalid file entry.")
        source_path = item.get("source_path")
        local_path = item.get("local_path")
        digest = item.get("sha256")
        if not all(isinstance(v, str) and v for v in (source_path, local_path, digest)):
            raise SyncError("Existing lock file entries must contain source_path, local_path and sha256.")
        if not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise SyncError(f"Invalid SHA-256 digest in lock file for {source_path}.")
        safe_relative_path(source_path)
        expected_local = (SNAPSHOT_ROOT / safe_relative_path(source_path)).as_posix()
        if local_path != expected_local or not is_managed_source_path(source_path):
            raise SyncError(f"Unexpected managed path in lock file: {local_path}")
        if source_path in result:
            raise SyncError(f"Duplicate source path in lock file: {source_path}")
        result[source_path] = item
    return result


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(content)
        os.replace(temporary_name, path)
    except Exception:
        try:
            os.unlink(temporary_name)
        except OSError:
            pass
        raise


def retain_removed_entries(
    file_entries: list[dict[str, str]],
    previous: dict[str, dict[str, Any]],
    removed_upstream: list[str],
) -> list[dict[str, str]]:
    """Keep locally retained files in the lock so stale provenance survives future updates."""
    retained = list(file_entries)
    present = {entry["source_path"] for entry in retained}
    for source_path in removed_upstream:
        if source_path in present:
            continue
        old_entry = previous.get(source_path)
        if old_entry is not None:
            retained.append({
                "source_path": source_path,
                "local_path": old_entry["local_path"],
                "sha256": old_entry["sha256"],
            })
    return retained


def build_lock(
    default_branch: str,
    commit_sha: str,
    file_entries: list[dict[str, str]],
    old_lock: dict[str, Any] | None,
) -> dict[str, Any]:
    now = utc_now()
    old_source = (old_lock or {}).get("rules_source", {})
    same_revision = old_source.get("commit") == commit_sha
    updated_at = old_source.get("updated_at", old_source.get("adopted_at", now)) if same_revision else now
    adopted_branch = old_source.get("default_branch_at_adoption", default_branch)
    return {
        "schema_version": "1.0.0",
        "rules_source": {
            "repository": REPOSITORY_URL,
            "default_branch_at_adoption": adopted_branch,
            "default_branch_at_last_update": default_branch,
            "commit": commit_sha,
            "adopted_at": old_source.get("adopted_at", now),
            "updated_at": updated_at,
        },
        "snapshot": {
            "path": SNAPSHOT_ROOT.as_posix() + "/",
            "preserve_source_directory_structure": True,
            "managed": True,
            "include_paths": ["README.md", *INCLUDE_PREFIXES],
            "excluded_paths": ["AGENTS.md"],
            "files": file_entries,
        },
        "update_policy": {
            "review_required": True,
            "auto_merge": False,
            "overwrite_project_instructions": False,
            "overwrite_local_modifications": False,
        },
    }


def run(args: argparse.Namespace) -> int:
    if args.timeout <= 0:
        raise SyncError("--timeout must be a positive number of seconds.")
    root = Path(args.project_root).expanduser().resolve()
    if not root.is_dir():
        raise SyncError(f"Project root does not exist or is not a directory: {root}")

    default_branch, commit_sha, source_paths = resolve_source(args.ref, args.timeout)
    if args.mapping_file:
        from project_rules_mapping_sync import run_mapped
        return run_mapped(
            args, root=root, default_branch=default_branch, commit_sha=commit_sha,
            source_paths=source_paths, fetch_raw=fetch_raw, safe_destination=safe_destination,
            atomic_write=atomic_write, utc_now=utc_now, repository_url=REPOSITORY_URL,
            lock_path=LOCK_PATH.as_posix(), snapshot_root=SNAPSHOT_ROOT.as_posix(),
            is_managed_source_path=is_managed_source_path, sync_error=SyncError,
        )
    old_lock = load_lock(root)
    previous = old_file_index(old_lock)
    fetched: dict[str, str] = {}
    conflicts: list[str] = []
    changes: list[str] = []
    file_entries: list[dict[str, str]] = []

    for source_path in source_paths:
        content = fetch_raw(source_path, commit_sha, args.timeout)
        digest = sha256_text(content)
        local_rel = (SNAPSHOT_ROOT / safe_relative_path(source_path)).as_posix()
        local_file = safe_destination(root, local_rel)
        old_entry = previous.get(source_path)

        classification = classify_local_file(local_file, digest, old_entry)
        if classification == "CONFLICT":
            conflicts.append(f"{local_rel} (local file differs from its last managed version)")
        elif classification == "UPDATE":
            changes.append(f"UPDATE {local_rel}")
        elif classification == "ADD":
            changes.append(f"ADD    {local_rel}")
        else:
            changes.append(f"OK     {local_rel}")

        fetched[source_path] = content
        file_entries.append({
            "source_path": source_path,
            "local_path": local_rel,
            "sha256": digest,
        })

    old_paths = set(previous)
    new_paths = set(source_paths)
    removed_upstream = sorted(old_paths - new_paths)

    bootstrap: dict[str, str] = {}
    for local_path, source_path in BOOTSTRAP_FILES.items():
        destination = safe_destination(root, local_path)
        if not destination.exists():
            bootstrap[local_path] = fetch_raw(source_path, commit_sha, args.timeout)

    if conflicts:
        print("CONFLICTS — no files were written:")
        for conflict in conflicts:
            print(f"  - {conflict}")
        print("Reconcile local edits manually, then rerun. The script never overwrites local modifications.")
        return 2

    # Retain removed upstream files in the inventory; never delete their local copies.
    file_entries = retain_removed_entries(file_entries, previous, removed_upstream)
    lock = build_lock(default_branch, commit_sha, file_entries, old_lock)
    lock_content = json.dumps(lock, ensure_ascii=False, indent=2) + "\n"

    print(f"Rules source: {REPOSITORY_URL}")
    print(f"Default branch observed: {default_branch}")
    print(f"Pinned commit: {commit_sha}")
    print(f"Project root: {root}")
    for line in changes:
        print(line)
    for local_path in bootstrap:
        print(f"BOOTSTRAP {local_path}")
    if removed_upstream:
        print("STALE FILES — retained; review manually (nothing is deleted):")
        for source_path in removed_upstream:
            print(f"  - {(SNAPSHOT_ROOT / safe_relative_path(source_path)).as_posix()}")

    lock_missing = not safe_destination(root, LOCK_PATH.as_posix()).exists()
    if lock_missing:
        print(f"LOCK   {LOCK_PATH.as_posix()} (not yet installed)")
    if not args.apply:
        print("\nCHECK ONLY: no files were written. Re-run with --apply to install/update the snapshot.")
        return 1 if lock_missing or any(line.startswith(("ADD ", "UPDATE ")) for line in changes) or bootstrap or removed_upstream else 0

    # Write only after the entire source snapshot has been fetched and conflict-checked.
    for source_path, content in fetched.items():
        local_rel = (SNAPSHOT_ROOT / safe_relative_path(source_path)).as_posix()
        destination = safe_destination(root, local_rel)
        if not destination.exists() or sha256_text(destination.read_text(encoding="utf-8")) != sha256_text(content):
            atomic_write(destination, content)

    for local_path, content in bootstrap.items():
        atomic_write(safe_destination(root, local_path), content)

    atomic_write(safe_destination(root, LOCK_PATH.as_posix()), lock_content)
    print("\nAPPLIED: snapshot and lock manifest written. No Git commit, push, merge or deployment was performed.")
    if "AGENTS.md" in bootstrap:
        print("ACTION REQUIRED: fill in the project-specific placeholders in the newly created AGENTS.md.")
    if removed_upstream:
        print("ACTION REQUIRED: review retained stale files and remove them manually only after inspection.")
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check or safely apply a pinned local snapshot of Andreas-GER/rules."
    )
    parser.add_argument("--project-root", default=".", help="Existing project directory (default: current directory).")
    parser.add_argument("--ref", help="Optional branch, tag or commit; default is the repository's current default branch.")
    parser.add_argument("--apply", action="store_true", help="Write changes. Without this flag the script is check-only.")
    parser.add_argument("--mapping-file", help="Optional JSON source-to-destination mapping; enables mapped mode.")
    parser.add_argument("--timeout", type=int, default=30, help="HTTP timeout in seconds (default: 30).")
    return parser.parse_args()


if __name__ == "__main__":
    try:
        raise SystemExit(run(parse_args()))
    except SyncError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        raise SystemExit(2)
