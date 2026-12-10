import hashlib, importlib.util, json, tempfile, unittest
from pathlib import Path

MODULE = Path(__file__).resolve().parents[1] / "scripts" / "project_rules_mapping.py"
SPEC = importlib.util.spec_from_file_location("project_rules_mapping", MODULE)
mapping = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mapping)
MappingError = mapping.MappingError
classify_adoption = mapping.classify_adoption
load_mapping_document = mapping.load_mapping_document
resolve_destination = mapping.resolve_destination
validate_source_scope = mapping.validate_source_scope

def digest(s): return hashlib.sha256(s.encode("utf-8")).hexdigest()

class MappingTests(unittest.TestCase):
    def mapping(self, source="docs/ai/A.md", dest="docs/local/A.md"):
        return json.dumps({"version":1,"mappings":{source:dest}})
    def test_explicit_mapping(self):
        self.assertEqual(load_mapping_document(self.mapping()), {"docs/ai/A.md":"docs/local/A.md"})
    def test_boolean_is_not_a_valid_mapping_version(self):
        with self.assertRaises(MappingError): load_mapping_document(json.dumps({"version": True, "mappings": {"docs/ai/A.md": "docs/local/A.md"}}))
    def test_duplicate_json_keys(self):
        raw = '{"version":1,"mappings":{"docs/ai/A.md":"docs/A.md","docs/ai/A.md":"docs/B.md"}}'
        with self.assertRaises(MappingError): load_mapping_document(raw)
    def test_case_insensitive_destination_collision(self):
        raw=json.dumps({"version":1,"mappings":{"docs/ai/A.md":"docs/Local/A.md","docs/ai/B.md":"docs/local/a.md"}})
        with self.assertRaises(MappingError): load_mapping_document(raw)
    def test_protects_nested_agent_instruction_files(self):
        for dest in ("docs/AGENTS.md", "nested/GEMINI.md", "docs/project-rules/README.md/child.md"):
            with self.subTest(dest=dest), self.assertRaises(MappingError):
                load_mapping_document(self.mapping(dest=dest))
    def test_duplicate_destination(self):
        raw=json.dumps({"version":1,"mappings":{"docs/ai/A.md":"docs/local/A.md","docs/ai/B.md":"docs/local/A.md"}})
        with self.assertRaises(MappingError): load_mapping_document(raw)
    def test_rejects_traversal_absolute_drive_backslash(self):
        for s,d in [("../x","docs/x"),("/x","docs/x"),("C:/x","docs/x"),("docs\\\\x","docs/x"),("docs/x","../x"),("docs/x","D:/x")]:
            with self.subTest(s=s,d=d), self.assertRaises(MappingError): load_mapping_document(self.mapping(s,d))
    def test_rejects_windows_reserved_names_and_ambiguous_components(self):
        for dest in ("docs/CON.txt", "docs/nul", "docs/LPT1.log", "docs/trailing./file.md", "docs/trailing /file.md", "docs/control\\x01.md"):
            with self.subTest(dest=dest), self.assertRaises(MappingError):
                load_mapping_document(self.mapping(dest=dest))
    def test_rejects_protected_and_snapshot_paths(self):
        for d in ("AGENTS.md","docs/project-rules/UNIVERSAL/a.md","docs/project-rules/PROJECT-RULES-LOCK.json"):
            with self.subTest(d=d), self.assertRaises(MappingError): load_mapping_document(self.mapping(dest=d))
    def test_rejects_unknown_scope(self):
        with self.assertRaises(MappingError): validate_source_scope({"private/a":"docs/a"},lambda _:False)
    def test_rejects_file_as_parent(self):
        with tempfile.TemporaryDirectory() as root:
            p = Path(root)
            (p / "blocked").write_text("file", encoding="utf-8")
            with self.assertRaises(MappingError): resolve_destination(p, "blocked/child.md")
    def test_rejects_symlink(self):
        with tempfile.TemporaryDirectory() as root, tempfile.TemporaryDirectory() as outside:
            p=Path(root)
            try: (p/"linked").symlink_to(Path(outside),target_is_directory=True)
            except (OSError,NotImplementedError): self.skipTest("symlinks unavailable")
            with self.assertRaises(MappingError): resolve_destination(p,"linked/a.md")

class ClassificationTests(unittest.TestCase):
    def test_missing_is_adopt(self): self.assertEqual(classify_adoption(None,"new",None,digest),"ADOPT")
    def test_identical_existing_is_same(self): self.assertEqual(classify_adoption("x","x",None,digest),"SAME")
    def test_divergent_unmanaged_is_conflict(self): self.assertEqual(classify_adoption("local","upstream",None,digest),"CONFLICT")
    def test_managed_unchanged_file_can_update(self): self.assertEqual(classify_adoption("old","new",digest("old"),digest),"UPDATE")
    def test_local_edit_is_conflict(self): self.assertEqual(classify_adoption("edit","new",digest("old"),digest),"CONFLICT")

if __name__ == "__main__": unittest.main()
