import unittest

from ledger.orders import new_order
from ledger.refunds import refund


class RefundTests(unittest.TestCase):
    def test_partial_refund_returns_remaining(self):
        order = new_order(1000)
        self.assertEqual(refund(order, 300), 700)
        self.assertEqual(order["refunded"], 300)

    def test_refund_up_to_full_balance(self):
        order = new_order(1000)
        self.assertEqual(refund(order, 1000), 0)

    def test_refund_exceeding_balance_raises(self):
        order = new_order(1000)
        refund(order, 600)
        with self.assertRaises(ValueError):
            refund(order, 500)
        self.assertEqual(order["refunded"], 600)

    def test_refund_must_be_integer_cents(self):
        with self.assertRaises(TypeError):
            refund(new_order(1000), 9.99)

    def test_refund_must_be_positive(self):
        with self.assertRaises(ValueError):
            refund(new_order(1000), 0)
        with self.assertRaises(ValueError):
            refund(new_order(1000), -100)
