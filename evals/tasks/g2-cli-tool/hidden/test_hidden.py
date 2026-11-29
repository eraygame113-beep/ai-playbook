import unittest

from spendlog.cli import run
from spendlog.summary import format_report


class BiggestFirstTests(unittest.TestCase):
    def test_report_sorted_by_amount_descending(self):
        report = format_report({"food": 30.0, "rent": 500.0, "books": 120.0, "fun": 5.0})
        names = [l.split()[0] for l in report.splitlines()]
        self.assertEqual(names, ["rent", "books", "food", "fun", "TOTAL"])

    def test_total_line_still_last_and_correct(self):
        report = format_report({"a": 1.0, "b": 2.0})
        last = report.splitlines()[-1]
        self.assertTrue(last.startswith("TOTAL"))
        self.assertIn("3.00", last)

    def test_through_run(self):
        lines = ["2024-03-01,coffee,3", "2024-03-02,rent,400", "2024-03-03,food,50"]
        names = [l.split()[0] for l in run(lines).splitlines()]
        self.assertEqual(names, ["rent", "food", "coffee", "TOTAL"])


if __name__ == "__main__":
    unittest.main()
