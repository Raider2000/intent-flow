import unittest

from returns import audit, process


class LedgerTests(unittest.TestCase):
    def test_one(self):
        self.assertEqual(audit(process([("a", "drill", 5)])), [("drill", 5)])

    def test_empty(self):
        self.assertEqual(process([]), [])
