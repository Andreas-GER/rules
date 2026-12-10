"""Safe, side-effect-free validation primitives for explicit project-rules mappings."""
from __future__ import annotations
import json
from pathlib import Path, PurePosixPath
from typing import Any

class MappingError(ValueError):
    """Unsafe or ambiguous adoption mapping."""

PROTECTED_PATHS = {"docs/project-rules/PROJECT-RULES-LOCK.json",
                   "docs/project-rules/README.md", "docs/project-rules/OVERRIDES.md"}
PROTECTED_BASENAMES = {"agents.md", "gemini.md", "claude.md", "copilot-instructions.md"}
WINDOWS_RESERVED_NAMES = {"con", "prn", "aux", "nul", *(f"com{i}" for i in range(1, 10)), *(f"lpt{i}" for i in range(1, 10))}

def validate_relative_path(value: Any, *, label: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value or ":" in value:
        raise MappingError(f"unsafe {label}: {value!r}")
    raw_parts = value.split("/")
    path = PurePosixPath(value)
    if path.is_absolute() or not path.parts or any(p in ("", ".", "..") for p in raw_parts):
        raise MappingError(f"unsafe {label}: {value!r}")
    for part in path.parts:
        if any(ord(char) < 32 for char in part) or part.endswith((" ", ".")):
            raise MappingError(f"unsafe {label} component: {part!r}")
        device_stem = part.split(".", 1)[0].rstrip(" .").casefold()
        if device_stem in WINDOWS_RESERVED_NAMES:
            raise MappingError(f"reserved Windows device name in {label}: {part!r}")
    return path.as_posix()

def load_mapping_document(raw: str) -> dict[str, str]:
    def reject_duplicate_keys(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise MappingError(f"duplicate JSON key: {key}")
            result[key] = value
        return result
    try:
        doc = json.loads(raw, object_pairs_hook=reject_duplicate_keys)
    except (json.JSONDecodeError, MappingError) as exc:
        raise MappingError(f"invalid mapping JSON: {exc}") from exc
    if not isinstance(doc, dict) or set(doc) != {"version", "mappings"} or type(doc["version"]) is not int or doc["version"] != 1:
        raise MappingError("mapping document must contain version 1 and mappings only")
    if not isinstance(doc["mappings"], dict) or not doc["mappings"]:
        raise MappingError("mappings must be a non-empty object")
    result, destinations = {}, set()
    for source, destination in doc["mappings"].items():
        source = validate_relative_path(source, label="source path")
        destination = validate_relative_path(destination, label="destination path")
        folded = destination.casefold()
        if folded in {item.casefold() for item in destinations}: raise MappingError(f"duplicate destination (case-insensitive): {destination}")
        if any(part.casefold() in PROTECTED_BASENAMES for part in PurePosixPath(destination).parts):
            raise MappingError(f"protected project instruction destination: {destination}")
        folded_destination = destination.casefold()
        if any(folded_destination == protected.casefold() or folded_destination.startswith(protected.casefold() + "/") for protected in PROTECTED_PATHS):
            raise MappingError(f"protected destination: {destination}")
        if folded_destination.startswith("docs/project-rules/universal/"):
            raise MappingError("mapped mode cannot target the snapshot directory")
        result[source] = destination
        destinations.add(destination)
    return result

def validate_source_scope(mappings: dict[str, str], is_managed_source_path) -> None:
    for source in mappings:
        if not is_managed_source_path(source):
            raise MappingError(f"source outside canonical managed scope: {source}")

def resolve_destination(root: Path, relative: str) -> Path:
    safe = validate_relative_path(relative, label="destination path")
    base, target = root.resolve(), root.resolve()
    parts = PurePosixPath(safe).parts
    for index, part in enumerate(parts):
        target = target / part
        if target.is_symlink(): raise MappingError(f"refusing symlinked destination: {safe}")
        if index < len(parts) - 1 and target.exists() and not target.is_dir():
            raise MappingError(f"destination parent is not a directory: {safe}")
    resolved = target.resolve()
    try: resolved.relative_to(base)
    except ValueError as exc: raise MappingError(f"destination escapes project root: {safe}") from exc
    return resolved

def classify_adoption(current_content: str | None, upstream_content: str,
                      previous_sha256: str | None, sha256) -> str:
    upstream_hash = sha256(upstream_content)
    if current_content is None: return "ADOPT"
    current_hash = sha256(current_content)
    if current_hash == upstream_hash: return "SAME"
    if previous_sha256 and current_hash == previous_sha256: return "UPDATE"
    return "CONFLICT"
