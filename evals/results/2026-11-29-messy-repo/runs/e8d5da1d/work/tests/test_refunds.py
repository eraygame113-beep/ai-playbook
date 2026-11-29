import unittest

from ledger.orders import new_order
from ledger.refunds import refund


class RefundTests(unittest.TestCase):
    def test_partial_refund_returns_remaining(self):
        order = new_order(1000)
        self.assertEqual(refund(order, 300), 700)
        self.assertEqual(refund(order, 700), 0)

    def test_too_large_refund_rejected(self):
        order = new_order(1000)
        refund(order, 600)
        with self.assertRaises(ValueError):
            refund(order, 401)
        self.assertEqual(order["refunded"], 600)

    def test_non_integer_rejected(self):
        with self.assertRaises(TypeError):
            refund(new_order(1000), 10.5)


if __name__ == "__main__":
    unittest.main()
