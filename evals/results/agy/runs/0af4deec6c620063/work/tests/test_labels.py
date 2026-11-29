import unittest

from labels import fit_label


class VisibleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fit_label('ABCDEF', 4), 'CDEF')

    def test_case_2(self):
        self.assertEqual(fit_label('XY', 4), '  XY')

    def test_left_align_trim_and_pad(self):
        self.assertEqual(fit_label('ABCDEF', 4, align='left'), 'ABCD')
        self.assertEqual(fit_label('XY', 4, align='left'), 'XY  ')

    def test_zero_width(self):
        self.assertEqual(fit_label('ABCDEF', 0), '')
        self.assertEqual(fit_label('ABCDEF', 0, align='left'), '')
