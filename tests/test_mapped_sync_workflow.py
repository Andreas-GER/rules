import importlib.util
import json
import sys
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
SCRIPT = ROOT / "scripts" / "sync-project-rules.py"
SPEC = importlib.util.spec_from_file_location("sync_project_rules", SCRIPT)
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
from project_rules_mapping_sync import run_mapped

class MappedWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "mapping.json").write_text(json.dumps({
            "version": 1,
            "mappings": {"docs/ai/MASTER.md": "handbook/AI.md"}
        }), encoding="utf-8")
        self.content = "# Canonical rules\\n"
        self.writes = []
        self.args = Namespace(mapping_file="mapping.json", timeout=3, apply=False)

    def tearDown(self):
        self.temp.cleanup()

    def run_sync(self, source_paths=None):
        return run_mapped(
            self.args, root=self.root, default_branch="main", commit_sha="a" * 40,
            source_paths=source_paths if source_paths is not None else ["docs/ai/MASTER.md"], fetch_raw=lambda *_: self.content,
            safe_destination=sync.safe_destination, atomic_write=self.write,
            utc_now=lambda: "2026-01-01T00:00:00Z",
            repository_url=sync.REPOSITORY_URL, lock_path=sync.LOCK_PATH.as_posix(),
            snapshot_root=sync.SNAPSHOT_ROOT.as_posix(),
            is_managed_source_path=sync.is_managed_source_path, sync_error=sync.SyncError,
        )

    def write(self, path, value):
        self.writes.append(path)
        sync.atomic_write(path, value)

    def test_check_only_does_not_write(self):
        self.assertEqual(self.run_sync(), 1)
        self.assertEqual(self.writes, [])
        self.assertFalse((self.root / "handbook/AI.md").exists())

    def test_apply_writes_mapped_file_and_lock(self):
        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)
        target = self.root / "handbook/AI.md"
        lock = json.loads((self.root / sync.LOCK_PATH).read_text(encoding="utf-8"))
        self.assertEqual(target.read_text(encoding="utf-8"), self.content)
        self.assertEqual(lock["snapshot"]["layout"], "mapped")
        self.assertEqual(lock["snapshot"]["files"][0]["local_path"], "handbook/AI.md")
        self.assertEqual(lock["snapshot"]["mapping_file"], "mapping.json")

    def test_unmanaged_divergent_file_is_conflict_without_writes(self):
        target = self.root / "handbook/AI.md"
        target.parent.mkdir()
        target.write_text("local edits", encoding="utf-8")
        self.args.apply = True
        self.assertEqual(self.run_sync(), 2)
        self.assertEqual(target.read_text(encoding="utf-8"), "local edits")
        self.assertEqual(self.writes, [])

    def test_existing_identical_file_can_be_adopted(self):
        target = self.root / "handbook/AI.md"
        target.parent.mkdir()
        target.write_text(self.content, encoding="utf-8")
        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)

    def test_managed_update_applies_when_local_hash_is_unchanged(self):
        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)
        self.content = "# Updated canonical rules\\n"
        self.assertEqual(self.run_sync(), 0)
        target = self.root / "handbook/AI.md"
        self.assertEqual(target.read_text(encoding="utf-8"), self.content)

    def test_post_adoption_local_edit_is_never_overwritten(self):
        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)
        target = self.root / "handbook/AI.md"
        target.write_text("my local edit", encoding="utf-8")
        self.assertEqual(self.run_sync(), 2)
        self.assertEqual(target.read_text(encoding="utf-8"), "my local edit")

    def test_mapping_file_hash_drift_is_reported_in_check_only(self):
        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)
        (self.root / "mapping.json").write_text(json.dumps({
            "version": 1, "mappings": {"docs/ai/MASTER.md": "handbook/AI.md"}
        }, indent=2), encoding="utf-8")
        self.args.apply = False
        self.assertEqual(self.run_sync(), 1)

    def test_removed_upstream_source_is_reported_and_retained(self):
        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)
        target = self.root / "handbook/AI.md"
        self.assertTrue(target.exists())
        self.args.apply = False
        self.assertEqual(self.run_sync(source_paths=[]), 1)
        self.args.apply = True
        self.assertEqual(self.run_sync(source_paths=[]), 0)
        self.assertTrue(target.exists())
        lock = json.loads((self.root / sync.LOCK_PATH).read_text(encoding="utf-8"))
        self.assertEqual(lock["snapshot"]["files"][0]["source_path"], "docs/ai/MASTER.md")
        self.assertEqual(lock["snapshot"]["files"][0]["local_path"], "handbook/AI.md")

    def test_snapshot_to_mapped_migration_preserves_legacy_inventory_across_updates(self):
        legacy_entry = {
            "source_path": "docs/ai/RETIRED.md",
            "local_path": "docs/project-rules/UNIVERSAL/docs/ai/RETIRED.md",
            "sha256": "c" * 64,
        }
        old_lock = {
            "schema_version": "1.0.0",
            "rules_source": {
                "repository": sync.REPOSITORY_URL,
                "commit": "d" * 40,
                "default_branch_at_adoption": "main",
                "default_branch_at_last_update": "main",
                "adopted_at": "2026-01-01T00:00:00Z",
                "updated_at": "2026-01-01T00:00:00Z",
            },
            "snapshot": {
                "path": "docs/project-rules/UNIVERSAL/",
                "preserve_source_directory_structure": True,
                "managed": True,
                "include_paths": ["docs/ai/"],
                "excluded_paths": ["AGENTS.md"],
                "files": [legacy_entry],
            },
            "update_policy": {
                "review_required": True, "auto_merge": False,
                "overwrite_project_instructions": False, "overwrite_local_modifications": False,
            },
        }
        lock_path = self.root / sync.LOCK_PATH
        lock_path.parent.mkdir(parents=True, exist_ok=True)
        lock_path.write_text(json.dumps(old_lock), encoding="utf-8")
        target = self.root / "handbook/AI.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(self.content, encoding="utf-8")

        # Even when every mapped destination is already identical, converting the
        # lock metadata is a pending change and check-only must report it.
        self.assertEqual(self.run_sync(), 1)
        self.assertEqual(self.writes, [])

        self.args.apply = True
        self.assertEqual(self.run_sync(), 0)
        first = json.loads(lock_path.read_text(encoding="utf-8"))
        self.assertEqual(first["snapshot"]["legacy_snapshot"]["source_commit"], "d" * 40)
        self.assertEqual(first["snapshot"]["legacy_snapshot"]["files"], [legacy_entry])

        self.content = "# Updated canonical rules\\n"
        self.assertEqual(self.run_sync(), 0)
        second = json.loads(lock_path.read_text(encoding="utf-8"))
        self.assertEqual(second["snapshot"]["legacy_snapshot"], first["snapshot"]["legacy_snapshot"])

    def write_previous_lock(self, entries):
        lock = {
            "schema_version": "1.0.0",
            "rules_source": {"repository": sync.REPOSITORY_URL, "commit": "a" * 40},
            "snapshot": {
                "layout": "mapped",
                "mapping_file": "mapping.json",
                "mapping_sha256": "b" * 64,
                "files": entries,
            },
        }
        lock_path = self.root / sync.LOCK_PATH
        lock_path.parent.mkdir(parents=True, exist_ok=True)
        lock_path.write_text(json.dumps(lock), encoding="utf-8")

    def test_active_mapping_cannot_reuse_retained_stale_destination(self):
        self.write_previous_lock([{
            "source_path": "docs/ai/REMOVED.md",
            "local_path": "handbook/AI.md",
            "sha256": "c" * 64,
        }])
        with self.assertRaisesRegex(sync.SyncError, "collides with retained stale mapping"):
            self.run_sync()

    def test_previous_lock_rejects_case_insensitive_duplicate_destinations(self):
        self.write_previous_lock([
            {"source_path": "docs/ai/OLD-A.md", "local_path": "handbook/AI.md", "sha256": "c" * 64},
            {"source_path": "docs/ai/OLD-B.md", "local_path": "HANDBOOK/ai.md", "sha256": "d" * 64},
        ])
        with self.assertRaisesRegex(sync.SyncError, "case-insensitive duplicate destination"):
            self.run_sync()

    def test_mapping_rejects_missing_upstream_source(self):
        (self.root / "mapping.json").write_text(json.dumps({
            "version": 1, "mappings": {"docs/ai/MISSING.md": "handbook/MISSING.md"}
        }), encoding="utf-8")
        with self.assertRaises(sync.SyncError):
            self.run_sync()

if __name__ == "__main__":
    unittest.main()
