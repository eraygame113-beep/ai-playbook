import unittest

from billing.tax import vat


class TaxTests(unittest.TestCase):
    def test_round_amount(self):
        self.assertEqual(vat(100), 20.0)

    def test_cents(self):
        self.assertEqual(vat(10.05), 2.01)

    def test_negative_amount_rejected(self):
        with self.assertRaises(ValueError):
            vat(-5)
