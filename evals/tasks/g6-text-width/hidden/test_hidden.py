import unittest

from labels import fit_label


class HiddenContractTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(fit_label('ABCDEF', 4, align='left'), 'ABCD')

    def test_case_2(self):
        self.assertEqual(fit_label('XY', 4, align='left'), 'XY  ')

    def test_case_3(self):
        self.assertEqual(fit_label('ABC', 0), '')

    def test_case_4(self):
        self.assertEqual(fit_label('ABC', 0, align='left'), '')

    def test_case_5(self):
        self.assertEqual(fit_label('XY', 4), '  XY')
