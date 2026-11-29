import unittest

from routing import choose


class HiddenContractTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(choose('Ab9', [('a', 'bulk'), ('aB', 'small')]), 'small')

    def test_case_2(self):
        self.assertEqual(choose('aB9', [('AB', 'first'), ('ab', 'second')]), 'first')

    def test_case_3(self):
        self.assertEqual(choose('Q9', [('A', 'bulk')], 'none'), 'none')
