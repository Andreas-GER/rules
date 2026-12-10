import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "sync-project-rules.py"
SPEC = importlib.util.spec_from_file_location("sync_project_rules", SCRIPT)
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)


class RulesSyncTests(unittest.TestCase):
    def test_selects_only_documented_source_roots(self):
        self.assertTrue(sync.is_managed_source_path("README.md"))
        self.assertTrue(sync.is_managed_source_path("docs/ai/MASTER.md"))
        self.assertTrue(sync.is_managed_source_path("docs/adoption/GUIDE.md"))
        self.assertTrue(sync.is_managed_source_path("templates/adoption/AGENTS.md"))
        self.assertTrue(sync.is_managed_source_path("schemas/example.json"))
        self.assertFalse(sync.is_managed_source_path("AGENTS.md"))
        self.assertFalse(sync.is_managed_source_path(".github/workflows/release.yml"))

    def test_rejects_path_traversal_and_absolute_paths(self):
        for candidate in ("../outside.txt", "/etc/passwd", "docs/../../secret", r"docs\secret", ".", "C:/outside.txt"):
            with self.subTest(candidate=candidate):
                with self.assertRaises(sync.SyncError):
                    sync.safe_relative_path(candidate)


    def test_refuses_symlinked_destination(self):
        with tempfile.TemporaryDirectory() as directory, tempfile.TemporaryDirectory() as outside:
            root = Path(directory)
            try:
                (root / "docs").symlink_to(Path(outside), target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Symbolic link creation is not permitted in this environment.")
            with self.assertRaises(sync.SyncError):
                sync.safe_destination(root, "docs/project-rules/file.md")

    def test_classifies_new_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "new.md"
            self.assertEqual(sync.classify_local_file(path, "abc", None), "ADD")

    def test_classifies_unchanged_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "managed.md"
            path.write_text("same", encoding="utf-8")
            digest = sync.sha256_text("same")
            self.assertEqual(sync.classify_local_file(path, digest, {"sha256": digest}), "SAME")

    def test_updates_only_when_local_file_matches_last_managed_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "managed.md"
            path.write_text("old canonical", encoding="utf-8")
            old_digest = sync.sha256_text("old canonical")
            new_digest = sync.sha256_text("new canonical")
            self.assertEqual(sync.classify_local_file(path, new_digest, {"sha256": old_digest}), "UPDATE")

    def test_refuses_to_overwrite_local_modification(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "managed.md"
            path.write_text("user edit", encoding="utf-8")
            old_digest = sync.sha256_text("old canonical")
            new_digest = sync.sha256_text("new canonical")
            self.assertEqual(sync.classify_local_file(path, new_digest, {"sha256": old_digest}), "CONFLICT")

    def test_removed_upstream_entries_remain_tracked_across_updates(self):
        stale_path = "docs/ai/RETIRED-STANDARD.md"
        stale_entry = {
            "source_path": stale_path,
            "local_path": "docs/project-rules/UNIVERSAL/docs/ai/RETIRED-STANDARD.md",
            "sha256": "c" * 64,
        }
        previous = {stale_path: stale_entry}

        first_update_entries = sync.retain_removed_entries([], previous, [stale_path])
        first_lock = sync.build_lock("main", "a" * 40, first_update_entries, None)
        self.assertEqual(first_lock["snapshot"]["files"], [stale_entry])

        # A second update still sees the removed source in the previous lock and
        # therefore continues to report/retain its provenance.
        second_previous = sync.old_file_index(first_lock)
        second_removed = sorted(set(second_previous) - {"README.md"})
        second_update_entries = sync.retain_removed_entries([], second_previous, second_removed)
        second_lock = sync.build_lock("main", "b" * 40, second_update_entries, first_lock)
        self.assertEqual(second_lock["snapshot"]["files"], [stale_entry])

    def test_reappearing_upstream_source_replaces_stale_lock_entry(self):
        stale_path = "docs/ai/RETIRED-STANDARD.md"
        old_entry = {
            "source_path": stale_path,
            "local_path": "docs/project-rules/UNIVERSAL/docs/ai/RETIRED-STANDARD.md",
            "sha256": "c" * 64,
        }
        active_entry = {
            "source_path": stale_path,
            "local_path": old_entry["local_path"],
            "sha256": "d" * 64,
        }
        retained = sync.retain_removed_entries([active_entry], {stale_path: old_entry}, [stale_path])
        self.assertEqual(retained, [active_entry])

    def test_reappearing_source_never_overwrites_a_modified_retained_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "retained.md"
            path.write_text("local edit to stale file", encoding="utf-8")
            old_digest = sync.sha256_text("last managed content")
            new_digest = sync.sha256_text("reintroduced upstream content")
            self.assertEqual(
                sync.classify_local_file(path, new_digest, {"sha256": old_digest}),
                "CONFLICT",
            )

    def test_lock_preserves_original_adoption_timestamp_for_same_revision(self):
        old = {
            "rules_source": {
                "commit": "a" * 40,
                "adopted_at": "2026-01-02T03:04:05Z",
                "updated_at": "2026-01-03T03:04:05Z"
            }
        }
        lock = sync.build_lock("main", "a" * 40, [], old)
        self.assertEqual(lock["rules_source"]["adopted_at"], "2026-01-02T03:04:05Z")
        self.assertEqual(lock["rules_source"]["updated_at"], "2026-01-03T03:04:05Z")

    def test_new_revision_advances_update_timestamp_but_preserves_adoption(self):
        old = {"rules_source": {"commit": "a" * 40, "adopted_at": "2026-01-02T03:04:05Z"}}
        lock = sync.build_lock("main", "b" * 40, [], old)
        self.assertEqual(lock["rules_source"]["adopted_at"], "2026-01-02T03:04:05Z")
        self.assertNotEqual(lock["rules_source"]["updated_at"], "2026-01-02T03:04:05Z")


    def test_generated_lock_matches_manifest_contract(self):
        lock = sync.build_lock(
            "main",
            "a" * 40,
            [{
                "source_path": "README.md",
                "local_path": "docs/project-rules/UNIVERSAL/README.md",
                "sha256": "b" * 64
            }],
            None
        )
        self.assertEqual(set(lock), {"schema_version", "rules_source", "snapshot", "update_policy"})
        self.assertEqual(lock["rules_source"]["commit"], "a" * 40)
        self.assertEqual(lock["snapshot"]["files"][0]["sha256"], "b" * 64)
        self.assertFalse(lock["update_policy"]["auto_merge"])
        self.assertFalse(lock["update_policy"]["overwrite_local_modifications"])

    def test_lock_index_rejects_incomplete_entries(self):
        with self.assertRaises(sync.SyncError):
            sync.old_file_index({"snapshot": {"files": [{"source_path": "README.md"}]}})


if __name__ == "__main__":
    unittest.main()
