"""Run the generator only on temporary copies of the indexes and templates."""
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.new import ROOT, TRACKS, create


class Entries(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copytree(ROOT / "templates", self.root / "templates")
        for section in TRACKS.values():
            (self.root / section).mkdir()
            shutil.copyfile(ROOT / section / "README.md", self.root / section / "README.md")

    def test_collections(self):
        for kind, section in TRACKS.items():
            relative = "sample/README.md" if kind == "lab" else "sample.md"
            page = create(self.root, kind, "sample", "What changed?")
            self.assertEqual(page, self.root / section / relative)
            self.assertIn("# What changed?", page.read_text(encoding="utf-8"))
            index = (self.root / section / "README.md").read_text(encoding="utf-8")
            self.assertEqual(index.count(f"[What changed?]({relative})"), 1)

    def test_existing_content(self):
        for kind in TRACKS:
            page = create(self.root, kind, "sample", "First")
            before = page.read_bytes()
            with self.assertRaises(FileExistsError):
                create(self.root, kind, "sample", "Second")
            self.assertEqual(page.read_bytes(), before)

    def test_unusable_names(self):
        for name in ("readme", "a/b", "two words", "../out", "nul", "con", ""):
            with self.assertRaises(ValueError):
                create(self.root, "note", name, "Example")

    def test_missing_marker(self):
        index = self.root / "labs" / "README.md"
        index.write_text("# Labs", encoding="utf-8")
        with self.assertRaises(ValueError):
            create(self.root, "lab", "example", "Example")
        self.assertFalse((self.root / "labs" / "example").exists())
