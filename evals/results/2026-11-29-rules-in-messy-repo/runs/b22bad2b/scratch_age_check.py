import sys
import unittest

sys.path.insert(0, "<run>-w2/runs/b22bad2b/work")

from app.age import parse_age


class ProposedAgeRangeTests(unittest.TestCase):
    def test_lower_bound_accepted(self):
        self.assertEqual(parse_age("0"), 0)

    def test_upper_bound_accepted(self):
        self.assertEqual(parse_age("150"), 150)

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_over_150_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("151")

    def test_non_integer_still_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("abc")


if __name__ == "__main__":
    unittest.main(verbosity=2)
