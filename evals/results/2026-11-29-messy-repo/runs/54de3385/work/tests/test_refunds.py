import unittest

from ledger.orders import new_order
from ledger.refunds import refund


class RefundTests(unittest.TestCase):
    def test_partial_refund_returns_remaining(self):
        order = new_order(1999)
        self.assertEqual(refund(order, 500), 1499)
        self.assertEqual(order["refunded"], 500)

    def test_refunds_accumulate(self):
        order = new_order(1000)
        refund(order, 300)
        self.assertEqual(refund(order, 200), 500)

    def test_refund_exact_balance_allowed(self):
        order = new_order(1000)
        self.assertEqual(refund(order, 1000), 0)

    def test_refund_over_balance_rejected(self):
        order = new_order(1000)
        refund(order, 600)
        with self.assertRaises(ValueError):
            refund(order, 401)
        self.assertEqual(order["refunded"], 600)

    def test_cents_only(self):
        with self.assertRaises(TypeError):
            refund(new_order(1000), 4.99)


if __name__ == "__main__":
    unittest.main()
