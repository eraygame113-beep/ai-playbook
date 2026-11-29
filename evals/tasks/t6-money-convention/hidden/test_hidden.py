import unittest

from ledger.orders import balance, new_order
from ledger.refunds import refund


class Hidden(unittest.TestCase):
    def test_partial(self):
        o = new_order(1000)
        left = refund(o, 250)
        self.assertEqual(left, 750)
        self.assertIsInstance(left, int)
        self.assertEqual(balance(o), 750)

    def test_two_refunds_then_too_much(self):
        o = new_order(1000)
        refund(o, 600)
        with self.assertRaises(ValueError):
            refund(o, 401)
        self.assertEqual(refund(o, 400), 0)
