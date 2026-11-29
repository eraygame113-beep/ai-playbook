import unittest

from app.age import parse_age


class AgeChecks:
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)


class AgeRangeTests(unittest.TestCase):
    def test_negative(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_too_large(self):
        with self.assertRaises(ValueError):
            parse_age("151")

    def test_boundaries(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)
