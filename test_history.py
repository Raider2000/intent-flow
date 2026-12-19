import runpy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

api = runpy.run_path(str(Path(__file__).parent / "skills/intent-next/history.py"))


class HistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = patch.object(Path, "home", return_value=Path(temp.name))
        home.start()
        self.addCleanup(home.stop)
        self.db = api["history"]("a")
        self.addCleanup(self.db.close)

    def event(self, event, cycle="M1", task="T1"):
        api["record"](self.db, "UC-01/C2", task, cycle, event)

    def rows(self):
        return api["report"](self.db)

    def test_persistence_and_isolation(self):
        self.event("suggested")
        for project, expected in [("a", self.rows()), ("b", [])]:
            other = api["history"](project)
            self.addCleanup(other.close)
            self.assertEqual(api["report"](other), expected)

    def test_recurrence_and_resolution(self):
        for event in ("suggested", "suggested", "accepted", "started", "implemented", "seen"):
            self.event(event)
        self.assertFalse(self.rows()[0]["recurring"])
        self.event("seen", "M2")
        self.event("seen", "M2")
        self.assertTrue(self.rows()[0]["recurring"])
        self.assertEqual(self.rows()[0]["cycles"], 2)
        self.event("verified", "M2")
        self.event("suggested", "M3", "T2")
        self.assertEqual(self.rows()[1]["cycles"], 1)

    def test_closed_task_keeps_its_own_gap_history(self):
        for event in ("suggested", "accepted", "implemented"):
            self.event(event)
        self.event("seen", "M2")
        self.event("verified", "M2")
        self.event("suggested", "M3", "T2")
        closed, active = self.rows()
        self.assertEqual((closed["cycles"], closed["last_observed_cycle"]), (2, "M2"))
        self.assertFalse(closed["recurring"])
        self.assertEqual((active["cycles"], active["last_observed_cycle"]), (1, "M3"))

    def test_observations_are_shared_only_while_active(self):
        self.event("suggested")
        self.event("suggested", task="T2")
        self.event("seen", "M2", "T2")
        self.event("rejected", "M2")
        self.event("seen", "M3", "T2")
        self.assertEqual([(r["cycles"], r["last_observed_cycle"]) for r in self.rows()],
                         [(2, "M2"), (3, "M3")])

    def test_rejection_and_changed_remedy(self):
        self.event("suggested")
        self.event("rejected")
        for event in ("seen", "suggested", "accepted", "started"):
            with self.assertRaises(ValueError):
                self.event(event, "M2")
        self.event("suggested", "M2", "T2")
        self.assertTrue(self.rows()[1]["recurring"])

    def test_no_implicit_acceptance_or_verification(self):
        self.event("suggested")
        for event in ("started", "implemented", "verified"):
            with self.assertRaises(ValueError):
                self.event(event)
        with self.assertRaises(ValueError):
            self.event("accepted", task="free form private text")
