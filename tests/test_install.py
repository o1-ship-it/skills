import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"tools"))
from install import install, matches


class Installation(unittest.TestCase):
    def test_install_and_verify(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/"测试 目录"/"skills"
            with self.assertRaises(ValueError):
                install(dest, True)
            target = install(dest)
            self.assertEqual(install(dest), install(dest, True))
            self.assertTrue(matches(target))
            (target/"SKILL.md").write_text("local", encoding="utf8")
            with self.assertRaises(ValueError):
                install(dest)
            self.assertEqual((target/"SKILL.md").read_text(), "local")
