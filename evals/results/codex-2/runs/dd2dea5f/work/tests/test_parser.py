import unittest
from datetime import date

from spendlog.parser import ParseError, parse_line, parse_lines


class ParseLineTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(parse_line("2024-03-01,Food,12.50"),
                         (date(2024, 3, 1), "food", 12.5))

    def test_spaces_are_trimmed(self):
        self.assertEqual(parse_line(" 2024-03-01 , rent , 500 ")[1:], ("rent", 500.0))

    def test_wrong_field_count(self):
        with self.assertRaises(ParseError):
            parse_line("2024-03-01,food")

    def test_bad_date(self):
        with self.assertRaises(ParseError):
            parse_line("03/01/2024,food,5")

    def test_bad_amount(self):
        with self.assertRaises(ParseError):
            parse_line("2024-03-01,food,abc")

    def test_negative_amount(self):
        with self.assertRaises(ParseError):
            parse_line("2024-03-01,food,-5")


class ParseLinesTests(unittest.TestCase):
    def test_skips_blank_and_comments(self):
        lines = ["# header", "", "2024-03-01,food,5", "  "]
        self.assertEqual(len(parse_lines(lines)), 1)
