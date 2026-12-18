import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
check = runpy.run_path(str(ROOT / "musevid-storyboard/scripts/check.py"))["check"]


class Plans(unittest.TestCase):
    def test_examples(self):
        for name in ("plan.json", "night-ferry.json"):
            check(json.loads((ROOT / "examples" / name).read_text(encoding="utf-8")))

    def test_invalid_edits(self):
        for field, value in (("startMs", 4999), ("startMs", 5001), ("endMs", 5000),
                             ("motion", ""), ("id", "drum"), ("lipSync", 1)):
            with self.subTest(field=field, value=value):
                plan = json.loads((ROOT / "examples/plan.json").read_text(encoding="utf-8"))
                plan["shots"][1][field] = value
                with self.assertRaises(ValueError):
                    check(plan)
