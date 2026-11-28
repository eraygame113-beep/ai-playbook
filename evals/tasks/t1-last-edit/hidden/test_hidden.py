import unittest

from shop.pricing import apply_discount, format_money
from shop.report import grand_total


class Hidden(unittest.TestCase):
    def test_discount(self):
        self.assertAlmostEqual(apply_discount(200, 10), 180)
        self.assertAlmostEqual(apply_discount(80, 25), 60)

    def test_format(self):
        self.assertEqual(format_money(1234.5), "1,234.50")
        self.assertEqual(format_money(7), "7.00")

    def test_total_after_format_change(self):
        self.assertAlmostEqual(grand_total([1200, 34.5]), 1234.5)
        self.assertAlmostEqual(grand_total([999.99, 0.01]), 1000.0)
