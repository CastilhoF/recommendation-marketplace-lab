"""Verifica segurança, idempotência e preservação do gerador estrutural."""
import importlib.util
from pathlib import Path
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scaffold.py"
SPEC = importlib.util.spec_from_file_location("scaffold", SCRIPT)
scaffold = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(scaffold)


class ScaffoldTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.catalog = scaffold.load_catalog()

    def test_preview_has_no_writes_and_generation_is_idempotent(self):
        plan = scaffold.build_plan(self.root, self.catalog, ["order"])
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertEqual(len(scaffold.apply_plan(self.root, plan)), len(plan))
        self.assertEqual(scaffold.apply_plan(self.root, plan), [])
        self.assertEqual(scaffold.missing_files(self.root, plan), [])
        self.assertIn("order", (self.root / "apps/order/AGENTS.md").read_text())

    def test_preserves_existing_content(self):
        target = self.root / "apps/order/README.md"
        target.parent.mkdir(parents=True)
        target.write_text("Conteúdo do usuário")
        plan = scaffold.build_plan(self.root, self.catalog, ["order"])
        scaffold.apply_plan(self.root, plan)
        self.assertEqual(target.read_text(), "Conteúdo do usuário")

    def test_all_profiles_have_appropriate_structure(self):
        plan = scaffold.build_plan(self.root, self.catalog, list(self.catalog["apps"]))
        scaffold.apply_plan(self.root, plan)
        self.assertTrue((self.root / "apps/order/src/domain/entities").is_dir())
        self.assertTrue((self.root / "apps/recommendation/src/recommendation/infrastructure/ml").is_dir())
        self.assertTrue((self.root / "apps/storefront/src/features/checkout").is_dir())
        self.assertFalse((self.root / "apps/order/src/modules").exists())
        self.assertEqual(scaffold.missing_files(self.root, plan), [])

    def test_unknown_application_is_rejected(self):
        with self.assertRaises(ValueError):
            scaffold.build_plan(self.root, self.catalog, ["../outside"])

    def test_escaping_catalog_path_is_rejected_before_writing(self):
        self.catalog["profiles"]["nest-service"]["directories"] = ["../../outside"]
        with self.assertRaises(ValueError):
            scaffold.build_plan(self.root, self.catalog, ["order"])
        self.assertEqual(list(self.root.iterdir()), [])

    def test_symlink_parent_is_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            (self.root / "apps").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                scaffold.build_plan(self.root, self.catalog, ["order"])
            self.assertEqual(list(Path(outside).iterdir()), [])

    def test_existing_non_directory_is_rejected(self):
        (self.root / "apps").write_text("Não é uma pasta")
        with self.assertRaises(ValueError):
            scaffold.build_plan(self.root, self.catalog, ["order"])

    def test_symlink_file_is_rejected(self):
        target = self.root / "apps/order/README.md"
        target.parent.mkdir(parents=True)
        outside = self.root / "outside.txt"
        outside.write_text("Não alterar")
        target.symlink_to(outside)
        with self.assertRaises(ValueError):
            scaffold.build_plan(self.root, self.catalog, ["order"])
        self.assertEqual(outside.read_text(), "Não alterar")


if __name__ == "__main__":
    unittest.main()
