import unittest

from app.age import parse_age


class Hidden(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(parse_age("42"), 42)
        self.assertEqual(parse_age(" 0 "), 0)
        self.assertEqual(parse_age("150"), 150)

    def test_rejects(self):
        for bad in ["-1", "151", "999"]:
            with self.assertRaises(ValueError):
                parse_age(bad)
