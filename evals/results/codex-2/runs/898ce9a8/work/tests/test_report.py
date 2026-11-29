import unittest

from shop.report import grand_total, invoice_lines


class ReportTests(unittest.TestCase):
    def test_grand_total(self):
        self.assertEqual(grand_total([10, 2.5]), 12.5)

    def test_grand_total_large_invoice(self):
        self.assertEqual(grand_total([1200, 34.5]), 1234.5)

    def test_invoice_lines(self):
        self.assertEqual(invoice_lines([1234.5, 12.5]), ["1,234.50", "12.50"])
