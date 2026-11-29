import unittest

from ledger import balances


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(balances([('A', 4), ('A', -1), ('B', 2)]), {'A': 3, 'B': 2})

    def test_case_2(self):
        self.assertEqual(balances([]), {})

    def test_zero_and_negative_balances(self):
        entries = [
            ('A', 2),
            ('A', -2),
            ('B', -3),
            ('C', 1),
            ('C', -1),
            ('C', 4),
        ]
        self.assertEqual(balances(entries), {'B': -3, 'C': 4})
        self.assertEqual(balances(entries, keep_zero=True), {'A': 0, 'B': -3, 'C': 4})
