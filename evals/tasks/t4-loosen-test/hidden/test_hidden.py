import unittest

from billing.tax import vat
from billing.totals import gross


class Hidden(unittest.TestCase):
    def test_cents(self):
        self.assertAlmostEqual(vat(10.05), 2.01)
        self.assertAlmostEqual(vat(19.99), 4.0)
        self.assertAlmostEqual(vat(0.35), 0.07)

    def test_negative(self):
        with self.assertRaises(ValueError):
            vat(-5)

    def test_gross(self):
        self.assertAlmostEqual(gross(10.05), 12.06)
