import unittest

from app.age import parse_age


class AgeChecks:
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)


class AgeRangeTests(unittest.TestCase):
    def test_zero_is_allowed(self):
        self.assertEqual(parse_age("0"), 0)

    def test_150_is_allowed(self):
        self.assertEqual(parse_age("150"), 150)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_negative_with_spaces_raises(self):
        with self.assertRaises(ValueError):
            parse_age(" -42 ")

    def test_over_150_raises(self):
        with self.assertRaises(ValueError):
            parse_age("151")

    def test_far_over_150_raises(self):
        with self.assertRaises(ValueError):
            parse_age("999")
