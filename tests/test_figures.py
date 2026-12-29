"""Check the published votes, editable examples and packaging offline."""
from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from tools import install

ROOT = Path(__file__).resolve().parents[1]


class Figures(unittest.TestCase):
    def test_published_scores(self):
        cases = json.loads((ROOT / "tests/figures.json").read_text("utf8"))
        self.assertEqual(len({c["case"] for c in cases}), 6)
        table = (ROOT / "docs/figures.md").read_text("utf8").splitlines()
        for key in ("comprehension", "accuracy", "visual", "overall"):
            counts = Counter()
            for case in cases:
                self.assertRegex(case[key], r"^[+=-]{2}$")
                counts.update(case[key])
            row, = [s for s in table if s.startswith("| ") and key.title() + " |" in s]
            self.assertEqual([int(v) for v in row.split("|")[2:5]],
                             [counts[s] for s in "+=-"])

    def test_public_examples_are_editable_and_self_contained(self):
        for name in ["threshold", "reversal", "scheduling"]:
            root = ET.parse(ROOT / f"docs/figures/{name}.svg").getroot()
            self.assertTrue(root.tag.endswith("}svg"))
            self.assertTrue(root.findtext("{*}desc"))
            self.assertTrue(root.findall(".//{*}text"))
            for el in root.iter():
                self.assertNotIn(el.tag.split("}")[-1], {"image", "script", "foreignObject"})
                for attr, value in el.attrib.items():
                    if attr.endswith("href"):
                        self.assertTrue(value.startswith("#"))

    def test_installed_guide(self):
        name = "academic-paper-writing"
        with tempfile.TemporaryDirectory() as folder:
            target = install.install(Path(folder), name=name)
            ref = Path("references/figures.md")
            self.assertEqual((target / ref).read_bytes(), (ROOT / "skills" / name / ref).read_bytes())
            self.assertFalse(list(target.rglob("*.svg")))
