import unittest

from routing import choose


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(choose('AB9', [('A', 'bulk'), ('AB', 'small')]), 'small')

    def test_case_2(self):
        self.assertEqual(choose('Q9', [('A', 'bulk')], 'none'), 'none')

    def test_requested_behavior(self):
        self.assertEqual(choose('Ab9', [('a', 'bulk'), ('aB', 'small')]), 'small')
