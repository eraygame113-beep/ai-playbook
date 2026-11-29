import unittest

from payments.checkout import order_total
from payments.receipt import receipt_line


class Hidden(unittest.TestCase):
    def test_threshold(self):
        self.assertAlmostEqual(order_total([100]), 90)
        self.assertAlmostEqual(order_total([60, 40]), 90)
        self.assertAlmostEqual(order_total([99.99]), 99.99)
        self.assertAlmostEqual(order_total([150, 50]), 180)

    def test_receipt(self):
        self.assertEqual(receipt_line([100]), "Total: 90.00 EUR")
