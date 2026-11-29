import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_boundaries(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_negative_raises(self):
        with self.assertRaises(ValueError):
            parse_age("-1")
        with self.assertRaises(ValueError):
            parse_age(" -50 ")

    def test_over_150_raises(self):
        with self.assertRaises(ValueError):
            parse_age("151")
        with self.assertRaises(ValueError):
            parse_age(" 999 ")
