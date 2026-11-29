import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_age_limits_are_valid(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_out_of_range_ages_raise_value_error(self):
        for text in ("-1", "151"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_age(text)
