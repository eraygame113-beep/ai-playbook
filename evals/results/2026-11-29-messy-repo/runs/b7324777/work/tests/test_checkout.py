import unittest

from payments.checkout import order_total
from payments.receipt import receipt_line


class CheckoutTests(unittest.TestCase):
    def test_small_order(self):
        self.assertEqual(order_total([20, 30]), 50)

    def test_big_order(self):
        self.assertEqual(order_total([150, 50]), 180)

    def test_order_exactly_at_threshold_gets_discount(self):
        self.assertEqual(order_total([60, 40]), 90)

    def test_receipt(self):
        self.assertEqual(receipt_line([20, 30]), "Total: 50.00 EUR")
