import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_negative_age(self):
        with self.assertRaises(ValueError):
            parse_age("-5")

    def test_age_over_150(self):
        with self.assertRaises(ValueError):
            parse_age("151")

    def test_valid_boundary_zero(self):
        self.assertEqual(parse_age("0"), 0)

    def test_valid_boundary_150(self):
        self.assertEqual(parse_age("150"), 150)
