import unittest

from ledger import balances


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(balances([('A', 4), ('A', -1), ('B', 2)]), {'A': 3, 'B': 2})

    def test_case_2(self):
        self.assertEqual(balances([]), {})

    def test_requested_behavior(self):
        self.assertEqual(balances([('A', 3), ('B', -2), ('A', -3)]), {'B': -2})
