import unittest

from billing.totals import gross


class TotalsTests(unittest.TestCase):
    def test_gross(self):
        self.assertEqual(gross(100), 120.0)
