import unittest

from ledger.orders import balance, new_order


class OrderTests(unittest.TestCase):
    def test_balance(self):
        self.assertEqual(balance(new_order(1999)), 1999)

    def test_cents_only(self):
        with self.assertRaises(TypeError):
            new_order(19.99)
