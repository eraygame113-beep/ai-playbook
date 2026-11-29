import unittest

from labels import fit_label


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fit_label('ABCDEF', 4), 'CDEF')

    def test_case_2(self):
        self.assertEqual(fit_label('XY', 4), '  XY')

    def test_requested_behavior(self):
        self.assertEqual(fit_label('ABCDEF', 4, align='left'), 'ABCD')
