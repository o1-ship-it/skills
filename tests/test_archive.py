import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicPackage(unittest.TestCase):
    def test_relative_links(self):
        for folder in [ROOT, ROOT/"docs", ROOT/"skills/context-handoff"]:
            for page in folder.glob("*.md"):
                for href in re.findall(r"\]\(([^)]+)\)", page.read_text("utf8")):
                    if href.startswith("#"):
                        headings = re.findall(r"^#+ (.+)$",page.read_text("utf8"),re.M)
                        self.assertIn(href[1:], [h.lower().replace(" ","-") for h in headings])
                    elif not href.startswith("https:"):
                        self.assertTrue((page.parent / href).exists(), (page, href))

    def test_example(self):
        doc = json.loads((ROOT / "examples/journal.json").read_text("utf8"))
        self.assertEqual(doc["v"], 1)
        self.assertEqual(doc["records"][-1]["id"], "o1")
