from datetime import date
import unittest

from window import contains


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 1)))

    def test_case_2(self):
        self.assertFalse(contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 8)))

    def test_inclusive_end(self):
        self.assertTrue(
            contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 8), inclusive_end=True)
        )
        self.assertFalse(
            contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 9), inclusive_end=True)
        )
        self.assertTrue(
            contains(date(2026, 2, 5), date(2026, 2, 5), date(2026, 2, 5), inclusive_end=True)
        )
        self.assertFalse(
            contains(date(2026, 2, 5), date(2026, 2, 5), date(2026, 2, 5))
        )
