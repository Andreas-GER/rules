import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = json.loads((ROOT / "schemas/project-rules-lock.schema.json").read_text(encoding="utf-8"))
COMMIT = "a" * 40
HASH = "b" * 64

def base_lock():
    return {
        "schema_version": "1.0.0",
        "rules_source": {
            "repository": "https://github.com/Andreas-GER/rules",
            "default_branch_at_adoption": "main",
            "default_branch_at_last_update": "main",
            "commit": COMMIT,
            "adopted_at": "2026-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z"
        },
        "snapshot": {
            "path": "docs/project-rules/UNIVERSAL/",
            "preserve_source_directory_structure": True,
            "managed": True,
            "include_paths": ["docs/ai/"],
            "excluded_paths": ["AGENTS.md"],
            "files": [{
                "source_path": "docs/ai/MASTER.md",
                "local_path": "docs/project-rules/UNIVERSAL/docs/ai/MASTER.md",
                "sha256": HASH
            }]
        },
        "update_policy": {
            "review_required": True,
            "auto_merge": False,
            "overwrite_project_instructions": False,
            "overwrite_local_modifications": False
        }
    }

class LockSchemaTests(unittest.TestCase):
    """Protect backwards compatibility and mapped-mode lock invariants."""
    def setUp(self):
        self.validator = Draft202012Validator(SCHEMA)

    def test_legacy_snapshot_lock_without_layout_remains_valid(self):
        # Legacy manifests intentionally omit snapshot.layout.
        lock = base_lock()
        self.assertEqual(list(self.validator.iter_errors(lock)), [])

    def test_mapped_lock_is_valid(self):
        lock = base_lock()
        lock["snapshot"].update({
            "preserve_source_directory_structure": False,
            "layout": "mapped",
            "mapping_file": "project-rules-map.json",
            "mapping_sha256": HASH,
            "files": [{
                "source_path": "docs/ai/MASTER.md",
                "local_path": "handbook/AI.md",
                "sha256": HASH
            }]
        })
        self.assertEqual(list(self.validator.iter_errors(lock)), [])

    def test_mapped_lock_can_preserve_legacy_snapshot_inventory(self):
        lock = base_lock()
        lock["snapshot"].update({
            "preserve_source_directory_structure": False,
            "layout": "mapped",
            "mapping_file": "project-rules-map.json",
            "mapping_sha256": HASH,
            "legacy_snapshot": {
                "source_commit": COMMIT,
                "path": "docs/project-rules/UNIVERSAL/",
                "files": [{
                    "source_path": "docs/ai/OLD.md",
                    "local_path": "docs/project-rules/UNIVERSAL/docs/ai/OLD.md",
                    "sha256": HASH
                }],
                "preserved_at": "2026-01-02T00:00:00Z"
            }
        })
        self.assertEqual(list(self.validator.iter_errors(lock)), [])

    def test_mapped_lock_requires_mapping_metadata(self):
        lock = base_lock()
        lock["snapshot"].update({
            "preserve_source_directory_structure": False,
            "layout": "mapped"
        })
        self.assertTrue(list(self.validator.iter_errors(lock)))

    def test_snapshot_layout_keeps_snapshot_structure(self):
        lock = base_lock()
        lock["snapshot"]["layout"] = "snapshot"
        self.assertEqual(list(self.validator.iter_errors(lock)), [])
        lock["snapshot"]["preserve_source_directory_structure"] = False
        self.assertTrue(list(self.validator.iter_errors(lock)))

if __name__ == "__main__":
    unittest.main()
