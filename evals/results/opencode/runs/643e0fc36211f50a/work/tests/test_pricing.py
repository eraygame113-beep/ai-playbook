import unittest

from shop.pricing import apply_discount, format_money


class PricingTests(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(apply_discount(50, 0), 50)

    def test_ten_percent_discount(self):
        self.assertEqual(apply_discount(200, 10), 180)

    def test_format(self):
        self.assertEqual(format_money(12.5), "12.50")

    def test_format_thousands_separator(self):
        self.assertEqual(format_money(1234.5), "1,234.50")

    def test_format_millions(self):
        self.assertEqual(format_money(1234567.891), "1,234,567.89")
