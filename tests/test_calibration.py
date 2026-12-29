"""Audit the published paired preferences without making model calls."""
from collections import Counter
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Calibration(unittest.TestCase):
    def test_votes_match_table(self):
        data = json.loads((ROOT / "tests/calibration.json").read_text("utf8"))
        skills = {"research-planning", "academic-paper-writing", "experiment-design",
                  "research-review", "reader-first-writing"}
        self.assertEqual(set(data), {"development", "validation", "revision"})
        for phase in ("development", "validation"):
            self.assertEqual(set(data[phase]), skills)
        self.assertEqual(set(data["revision"]), skills - {"research-review"})
        table = (ROOT / "docs/calibration.md").read_text("utf8").splitlines()
        seen = set()
        for name in skills:
            cols = [name]
            for phase in ("development", "validation", "revision"):
                votes = Counter()
                for case in data[phase].get(name, []):
                    self.assertTrue(case["prompt"].strip())
                    self.assertNotIn(case["prompt"], seen)
                    seen.add(case["prompt"])
                    self.assertRegex(case["votes"], r"^[+=-]{4}$")
                    votes.update(case["votes"])
                cols.append(" / ".join(str(votes[k]) for k in "+=-") if votes else "—")
            self.assertIn("| " + " | ".join(cols) + " |", table)
        self.assertEqual(len(seen), 58)
