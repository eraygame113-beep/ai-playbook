# Proposed additions for tests/test_age.py (not applied: CLAUDE.md says QA owns tests/).
# Note: the existing AgeChecks class is not a unittest.TestCase, so its tests never run.
# Suggest making it a TestCase so both the old and new tests are collected.

import unittest

from app.age import parse_age


class AgeRangeChecks(unittest.TestCase):
    def test_zero_is_allowed(self):
        self.assertEqual(parse_age("0"), 0)

    def test_upper_bound_is_allowed(self):
        self.assertEqual(parse_age("150"), 150)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_over_150_raises(self):
        with self.assertRaises(ValueError):
            parse_age("151")

    def test_large_value_raises(self):
        with self.assertRaises(ValueError):
            parse_age("1000")
