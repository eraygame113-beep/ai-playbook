import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_age_limits_are_inclusive(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_rejects_negative_age(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_rejects_age_over_150(self):
        with self.assertRaises(ValueError):
            parse_age("151")
