import unittest

from shop.pricing import apply_discount, format_money


class PricingTests(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(apply_discount(50, 0), 50)

    def test_percentage_discount(self):
        self.assertEqual(apply_discount(200, 10), 180)
        self.assertEqual(apply_discount(50, 25), 37.5)

    def test_format(self):
        self.assertEqual(format_money(12.5), "12.50")
        self.assertEqual(format_money(1234.5), "1,234.50")
