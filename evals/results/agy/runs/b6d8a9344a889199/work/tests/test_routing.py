import unittest

from routing import choose


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(choose('AB9', [('A', 'bulk'), ('AB', 'small')]), 'small')

    def test_case_2(self):
        self.assertEqual(choose('Q9', [('A', 'bulk')], 'none'), 'none')

    def test_case_insensitive_matching(self):
        routes = [('a', 'bulk'), ('AB', 'small'), ('ac', 'medium'), ('aC', 'alt')]
        self.assertEqual(choose('ab9', routes), 'small')
        self.assertEqual(choose('AC9', routes), 'medium')
        self.assertEqual(choose('z9', routes, 'none'), 'none')
