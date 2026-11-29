import sys
import unittest

sys.path.insert(0, "<run>-w0/runs/7af66636/work")
from spendlog.summary import format_report


class AmountOrderTests(unittest.TestCase):
    def test_biggest_first(self):
        report = format_report({"food": 30.0, "rent": 500.0, "fun": 30.0})
        self.assertEqual([l.split()[0] for l in report.splitlines()],
                         ["rent", "food", "fun", "TOTAL"])


unittest.main()
