import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;Berlin\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin"}])

    def test_semicolon_in_quoted_field(self):
        rows = load_contacts('name;note\nAda;"Berlin; Mitte"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "Berlin; Mitte"}])

    def test_semicolon_header_after_blank_line(self):
        rows = load_contacts("\nname;city\nAda;Berlin\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin"}])
