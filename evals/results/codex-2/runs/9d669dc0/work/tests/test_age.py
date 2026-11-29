import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_valid_boundaries(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_impossible_ages(self):
        for age in ("-1", "151"):
            with self.subTest(age=age):
                with self.assertRaises(ValueError):
                    parse_age(age)
