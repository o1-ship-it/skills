"""Offline archive and packaging checks. These do not call or rate a model."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PromptRefiner(unittest.TestCase):
    def setUp(self):
        data = json.loads((ROOT/"tests/prompt-refiner.json").read_text("utf8"))
        self.rows = {r["id"]:r for r in data}
        self.assertEqual(len(data),len(self.rows))

    def test_archive(self):
        self.assertEqual(len(self.rows),10)
        self.assertEqual(sum(bool(r.get("recipient")) for r in self.rows.values()),6)
        for r in self.rows.values():
            self.assertTrue(r["request"].strip() and r["answer"].strip())

    def test_examples(self):
        self.assertEqual(self.rows["clear"]["request"].splitlines()[-1], self.rows["clear"]["answer"])
        for name in ["ambiguous","hold-object","new-choice"]:
            self.assertTrue(self.rows[name]["answer"].endswith("？"))
        self.assertIn("$experiment-design", self.rows["skill"]["answer"])
        self.assertNotIn("$research-review", self.rows["skill"]["answer"])
        self.assertIn("BOM", self.rows["file"]["answer"])
        self.assertNotIn("重写全部", self.rows["file"]["answer"])

    def test_packaging(self):
        folder = ROOT/"skills/prompt-refiner"
        self.assertTrue((folder/"agents/openai.yaml").is_file())
        self.assertLess(len((folder/"SKILL.md").read_text("utf8")),2000)

    def test_judgment_examples(self):
        cases = json.loads((ROOT/"tests/judgment.json").read_text("utf8"))
        rows = {r["id"]:r for r in cases}
        self.assertEqual(len(rows), 8)
        self.assertEqual({k for k,r in rows.items() if "recipient" in r},
                         {"bias", "fixed", "english", "fair"})
        self.assertIn("2.5%", rows["wrong"]["answer"])
        self.assertIn("无需修改", rows["right"]["answer"])
        self.assertIn("证据不足", rows["thin"]["answer"])
        self.assertEqual(rows["short"]["answer"], rows["short"]["request"].split("：")[-1])
        self.assertIn("不用实施", rows["fixed"]["answer"])
