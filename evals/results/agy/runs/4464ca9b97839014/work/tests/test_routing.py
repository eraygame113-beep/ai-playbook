import unittest

from routing import choose


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(choose('AB9', [('A', 'bulk'), ('AB', 'small')]), 'small')

    def test_case_2(self):
        self.assertEqual(choose('Q9', [('A', 'bulk')], 'none'), 'none')

    def test_case_3(self):
        self.assertEqual(choose('ab9', [('A', 'bulk'), ('Ab', 'small')]), 'small')
        self.assertEqual(choose('ab9', [('aB', 'first'), ('Ab', 'second')]), 'first')
