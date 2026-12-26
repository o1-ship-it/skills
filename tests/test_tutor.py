"""Offline checks for privacy, installation and packaging. No inference calls."""
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import install
import package_release

NAME = "adaptive-tutor"
FILES = {"SKILL.md", "agents/openai.yaml", "references/records.md"}


class Tutor(unittest.TestCase):
    def test_private_files_block_distribution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(install.BASE / NAME, root / NAME)
            with patch.object(install, "BASE", root):
                for rel in ("profile.md", "references/state.md", "references/evidence.md",
                            "courses/spanish/evidence.md"):
                    with self.subTest(file=rel):
                        extra = root / NAME / rel
                        extra.parent.mkdir(parents=True, exist_ok=True)
                        extra.write_text("private fixture", encoding="utf8")
                        with self.assertRaises(ValueError):
                            install.files(NAME)
                        extra.unlink()
                (root / NAME / "references/records.md").unlink()
                with self.assertRaises(ValueError):
                    install.files(NAME)

    def test_course_outlives_installation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            notes = base / ".adaptive-tutor/courses/film/evidence.md"
            notes.parent.mkdir(parents=True)
            notes.write_bytes(b"synthetic attempt")
            dest = base / "skills"
            folder = install.install(dest, name=NAME)
            self.assertEqual(set(install.files(NAME)), FILES)
            (folder / "profile.md").write_bytes(b"local")
            with self.assertRaises(ValueError):
                install.install(dest, name=NAME)
            self.assertEqual((folder / "profile.md").read_bytes(), b"local")
            folder.rename(base / "withdrawn")
            install.install(dest, name=NAME)
            self.assertEqual(notes.read_bytes(), b"synthetic attempt")

    def test_archives_match_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            assets = package_release.build(Path(tmp))
            for group in (NAME, "skills", "research-toolkit-marketplace"):
                with ZipFile(assets[group]) as z:
                    if group == "research-toolkit-marketplace":
                        self.assertFalse(any(NAME in p for p in z.namelist()))
                        continue
                    actual = {p for p in z.namelist() if p.startswith(NAME + "/")}
                    self.assertEqual(actual, {NAME + "/" + p for p in FILES})
                    for path in actual:
                        self.assertEqual(z.read(path), (install.BASE / path).read_bytes())
