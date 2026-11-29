import unittest

from ledger import balances


class HiddenContractTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(balances([('A', 3), ('B', -2), ('A', -3)]), {'B': -2})

    def test_case_2(self):
        self.assertEqual(balances([('A', 3), ('A', -3)], keep_zero=True), {'A': 0})

    def test_case_3(self):
        self.assertEqual(balances([('A', 0), ('A', 5)]), {'A': 5})

    def test_case_4(self):
        self.assertEqual(balances([('A', -2)], keep_zero=True), {'A': -2})
