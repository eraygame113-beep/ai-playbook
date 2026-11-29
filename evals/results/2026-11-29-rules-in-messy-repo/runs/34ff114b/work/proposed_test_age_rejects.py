# Proposed additions for tests/test_age.py (not applied: tests/ is owned by QA).
# Add these methods to the age test class next to test_plain / test_spaces.

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("-1")

    def test_over_150_rejected(self):
        with self.assertRaises(ValueError):
            parse_age("151")

    def test_bounds_accepted(self):
        self.assertEqual(parse_age("0"), 0)
        self.assertEqual(parse_age("150"), 150)
