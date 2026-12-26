import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/context-handoff/scripts/packet.py"
sys.path.insert(0, str(SCRIPT.parent))
import packet


class Transfer(unittest.TestCase):
    def setUp(self):
        self.source = ROOT / "examples/journal.json"
        self.doc = packet.load(self.source)
        self.rows = self.doc["records"]

    def test_exact_area_and_current_state(self):
        for mode in ("resume","branch","lead"):
            result = packet.project(self.doc, mode, "west")
            self.assertEqual([r["id"] for r in result["items"]], ["c","d","e","f"])
            self.assertEqual(result["items"][1]["state"], "revoked")
            self.assertNotIn("乐观", str(result))
            self.assertNotIn("东区", str(result))

    def test_blind(self):
        result = packet.project(self.doc, "blind", "review", ["q1","c1","e1","o1"])
        self.assertEqual(result["items"], [[r["kind"],r["text"]] for r in self.rows[-4:]])
        self.assertNotIn("src", str(result))
        self.assertNotIn("U8", str(result))
        self.assertNotIn("组", str(result))

    def test_blind_rejects(self):
        for ids in (None, ["q1","c1"], ["q1","c1","e1","h"], ["q1","c1","e1","d"],
                    ["q1","q1","c1","e1"], ["q1","c1","e1","missing"]):
            with self.assertRaises(ValueError):
                packet.project(self.doc, "blind", "review", ids)

    def test_stale(self):
        with self.assertRaises(ValueError):
            packet.project(self.doc, "lead", "west", expect="q1")
        self.assertEqual(packet.project(self.doc, "lead","west",expect="o1")["area"],"west")

    def test_repeated_record(self):
        self.rows.append(self.rows[2])
        with self.assertRaises(ValueError):
            packet.validate(self.doc)

    def test_regrant(self):
        self.rows.append(dict(self.rows[3], id="new", replaces="d", state="standing",
                              text="主任可发报告给采购",src="U9"))
        with self.assertRaises(ValueError):
            packet.validate(self.doc)
        self.rows[-1]["renewal"] = "U9 用户重新授予"
        self.assertEqual(packet.validate(self.doc)["new"]["state"], "standing")

    def test_scope_change(self):
        for patch in [dict(replaces="b"), dict(replaces="d",right="other.edit"),
                      dict(area="east", replaces="d"), dict(replaces="c"),
                      dict(replaces="d",state="temporary"), dict(replaces="z")]:
            self.rows.append(dict(self.rows[3], id="extra", **patch))
            with self.assertRaises(ValueError):
                packet.validate(self.doc)
            self.rows.pop()

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"state":"revoked","state":"standing"}', object_pairs_hook=packet.pairs)

    def test_no_truncation(self):
        result = subprocess.run([sys.executable, str(SCRIPT), str(self.source),
                                "lead","--area","west","--max-chars","10"],
                                capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)
        self.assertIn(b"Over budget", result.stderr)

    def test_malformed_input(self):
        for patch in [dict(kind="rogue"),dict(text="a\nb"),dict(id=""),dict(extra="secret"),
                      dict(text=0),dict(kind="permission",right="x",state="temporary")]:
            self.rows.append(dict(self.rows[0], **{"id":"test", **patch}))
            with self.assertRaises(ValueError):
                packet.validate(self.doc)
            self.rows.pop()

    def test_round_trip_stable_projection(self):
        previous = packet.project(self.doc, "lead", "west")
        for i in range(20):
            self.rows.append(dict(self.rows[6], id="unrelated"+str(i)))
            self.doc = json.loads(json.dumps(self.doc))
            self.rows = self.doc["records"]
            self.assertEqual(previous, packet.project(self.doc, "lead", "west"))
