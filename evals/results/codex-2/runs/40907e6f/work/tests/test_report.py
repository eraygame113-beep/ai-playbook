import unittest

from shop.report import grand_total


class ReportTests(unittest.TestCase):
    def test_grand_total(self):
        self.assertEqual(grand_total([10, 2.5]), 12.5)

    def test_grand_total_large_invoice(self):
        self.assertEqual(grand_total([1200, 34.5]), 1234.5)

    def test_grand_total_with_grouped_lines(self):
        self.assertEqual(grand_total([1234.504, 0.004]), 1234.50)
