import unittest
from datetime import date

from spendlog.cli import run
from spendlog.summary import filter_month, format_report, total_by_category

ENTRIES = [
    (date(2024, 3, 1), "food", 10.0),
    (date(2024, 3, 2), "rent", 500.0),
    (date(2024, 4, 1), "food", 20.0),
]


class TotalsTests(unittest.TestCase):
    def test_total_by_category(self):
        self.assertEqual(total_by_category(ENTRIES), {"food": 30.0, "rent": 500.0})

    def test_filter_month(self):
        self.assertEqual(len(filter_month(ENTRIES, 2024, 3)), 2)


class ReportTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(format_report({}), "No expenses.")

    def test_total_line(self):
        report = format_report({"food": 30.0, "rent": 500.0})
        self.assertTrue(report.splitlines()[-1].startswith("TOTAL"))
        self.assertIn("530.00", report.splitlines()[-1])

    def test_biggest_amount_first(self):
        report = format_report({"bills": 40.0, "rent": 500.0, "food": 300.0})
        self.assertEqual([l.split()[0] for l in report.splitlines()],
                         ["rent", "food", "bills", "TOTAL"])

    def test_ties_sorted_alphabetically(self):
        report = format_report({"travel": 20.0, "books": 20.0, "rent": 50.0})
        self.assertEqual([l.split()[0] for l in report.splitlines()],
                         ["rent", "books", "travel", "TOTAL"])


class RunTests(unittest.TestCase):
    def test_run_with_month(self):
        lines = ["2024-03-01,food,10", "2024-04-01,food,20"]
        self.assertIn("10.00", run(lines, month="2024-03"))
