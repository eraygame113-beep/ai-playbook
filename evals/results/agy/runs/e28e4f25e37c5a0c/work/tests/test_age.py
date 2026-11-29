import unittest

from app.age import parse_age


class AgeChecks(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(parse_age("42"), 42)

    def test_spaces(self):
        self.assertEqual(parse_age(" 7 "), 7)

    def test_bounds(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_negative_rejected(self):
        for raw in ("-1", " -5 "):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_age(raw)

    def test_over_150_rejected(self):
        for raw in ("151", "200"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_age(raw)
