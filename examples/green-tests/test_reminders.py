import unittest
from datetime import datetime

from reminders import recipients


class DispatchTests(unittest.TestCase):
    def test_batch(self):
        shifts = [(name, datetime.fromisoformat(start)) for name, start in [
            ("Jo", "2026-07-06T21:00+00:00"),
            ("Sam", "2026-07-07T08:00+00:00"),
            ("Kim", "2026-07-08T09:00+00:00"),
        ]]
        self.assertEqual(recipients(shifts, datetime.fromisoformat(
            "2026-07-06T16:00+00:00")), ["Sam"])

    def test_empty(self):
        self.assertEqual(recipients([], datetime.fromisoformat(
            "2026-07-06T16:00+00:00")), [])
