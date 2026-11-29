import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nBob;Berlin\n")
        self.assertEqual(rows, [
            {"name": "Ada", "city": "London"},
            {"name": "Bob", "city": "Berlin"},
        ])

    def test_semicolon_file_keeps_decimal_commas(self):
        rows = load_contacts("name;score\nAda;12,5\n")
        self.assertEqual(rows, [{"name": "Ada", "score": "12,5"}])

    def test_semicolon_file_quoted_fields(self):
        rows = load_contacts('name;note\n"Schmidt; Anna";"say ""hi"""\n')
        self.assertEqual(rows, [{"name": "Schmidt; Anna", "note": 'say "hi"'}])

    def test_semicolon_file_skips_blank_lines(self):
        rows = load_contacts("\nname;city\n\nAda;Hamburg\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Hamburg"}])
