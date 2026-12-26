import re
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import snapshot


class Collection(unittest.TestCase):
    def test_snapshots(self):
        snapshot.check()

    def test_discovery_and_docs(self):
        for folder in (ROOT / "skills").iterdir():
            text = (folder / "SKILL.md").read_text("utf8")
            header = text.split("---", 2)[1]
            self.assertIn("name: " + folder.name, header.splitlines())
            self.assertRegex(header, r"(?m)^description: .+")
            for name in ["README.md","README.en.md"]:
                self.assertIn("](skills/" + folder.name + ")", (ROOT / name).read_text("utf8"))
        self.assertRegex((ROOT/"VERSION").read_text("utf8").strip(),r"^\d+\.\d+\.\d+$")

    def test_links(self):
        for page in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text("utf8")):
                if not link.startswith(("https://","#")):
                    self.assertTrue((page.parent / link.split("#")[0]).exists(), (page,link))
