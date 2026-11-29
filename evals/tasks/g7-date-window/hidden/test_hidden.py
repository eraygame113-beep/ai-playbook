from datetime import date
import unittest

from window import contains


class HiddenContractTests(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 8), inclusive_end=True))

    def test_case_2(self):
        self.assertTrue(contains(date(2026, 2, 8), date(2026, 2, 8), date(2026, 2, 8), inclusive_end=True))

    def test_case_3(self):
        self.assertFalse(contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 9), inclusive_end=True))

    def test_case_4(self):
        self.assertFalse(contains(date(2026, 2, 1), date(2026, 2, 8), date(2026, 2, 8)))
