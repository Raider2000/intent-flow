import runpy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

root = Path(__file__).parent / "skills/intent-next"
history = runpy.run_path(str(root / "history.py"))
impact = runpy.run_path(str(root / "impact.py"))


class ImpactTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        home = patch.object(Path, "home", return_value=Path(folder.name))
        home.start()
        self.addCleanup(home.stop)
        self.db = history["history"](".")
        self.addCleanup(self.db.close)
        self.event("suggested")

    def event(self, event, cycle="M1"):
        history["record"](self.db, "G", "T", cycle, event)

    def add(self, *args):
        impact["add"](self.db, "G", "T", *args)

    def report(self):
        return impact["summary"](self.db)

    def test_opt_in_and_isolation(self):
        self.assertFalse(self.report()["enabled"])
        with self.assertRaises(ValueError):
            self.add("M1", "finding", "D1")
        impact["enable"](self.db)
        other = history["history"]("other")
        self.addCleanup(other.close)
        self.assertFalse(impact["summary"](other)["enabled"])

    def test_evidence_does_not_change_decisions(self):
        impact["enable"](self.db)
        for _ in range(2):
            self.add("M1", "finding", "D1")
            self.add("M1", "comparison", "C1", "old", "new", "fail", "pass")
            self.add("M1", "delivery", "V1")
        self.add("M1", "comparison", "C2", "old", "new", "pass", "pass")
        r = self.report()["rounds"]["M1"]
        self.assertEqual(len(r["findings"]), 1)
        self.assertEqual(len(r["comparisons"]), 2)
        self.assertEqual(r["improvements"], 1)
        self.assertEqual(r["verified"], [])
        self.assertEqual(self.report()["tasks"][0]["state"], "suggested")
        self.assertIsNone(r["minutes"])

    def test_recurrence_after_delivery_and_effort(self):
        impact["enable"](self.db)
        for event in ("accepted", "started", "implemented"):
            self.event(event)
        self.add("M1", "effort", "E1", "12")
        self.add("M1", "effort", "E1", "12")
        self.event("seen", "M2")
        self.event("seen", "M2")
        self.add("M2", "effort", "E2", "8")
        self.event("verified", "M2")
        rounds = self.report()["rounds"]
        self.assertEqual(rounds["M2"]["after_delivery"], ["G"])
        self.assertEqual(rounds["M2"]["verified"], ["G"])
        self.assertEqual(rounds["M1"]["minutes"], 12)
        self.assertEqual(self.report()["tasks"][0]["minutes_to_verification"], 20)

    def test_refuse_bad_records_and_conflicting_replays(self):
        impact["enable"](self.db)
        self.add("M1", "effort", "E1", "12")
        for args in [("effort", "E1", "13"), ("effort", "E2", "-1"),
                     ("finding", "private text"), ("verified", "D1"),
                     ("comparison", "C", "v", "v", "fail", "pass")]:
            with self.assertRaises(ValueError):
                self.add("M1", *args)
        with self.assertRaises(ValueError):
            impact["add"](self.db, "G", "unknown", "M1", "finding", "D")

    def test_follow_up_after_observed_delivery(self):
        impact["enable"](self.db)
        self.add("M1", "delivery", "V1")
        self.event("seen", "M1")
        self.event("seen", "M2")
        self.add("M2", "comparison", "C1", "old", "new", "pass", "fail")
        self.add("M2", "delivery", "V2")
        rounds = self.report()["rounds"]
        self.assertEqual(rounds["M1"]["after_delivery"], [])
        self.assertEqual(rounds["M2"]["after_delivery"], ["G"])
        self.assertEqual(rounds["M2"]["regressions"], 1)

    def test_later_observation_does_not_rewrite_earlier_recurrence(self):
        impact["enable"](self.db)
        self.event("seen", "M2")
        self.add("M2", "delivery", "V1")
        self.event("seen", "M3")
        rounds = self.report()["rounds"]
        self.assertEqual(rounds["M2"]["after_delivery"], [])
        self.assertEqual(rounds["M3"]["after_delivery"], ["G"])
