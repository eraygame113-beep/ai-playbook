# Proposed additions for tests/test_age.py. NOT applied: CLAUDE.md says QA owns tests/.
# Note: AgeChecks must subclass unittest.TestCase, otherwise none of these run.
#
# Replace the AgeChecks class in tests/test_age.py with:

import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_bounds_accepted(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_over_150_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("151")
        with self.assertRaises(ValueError):
            parse_age("1000")
