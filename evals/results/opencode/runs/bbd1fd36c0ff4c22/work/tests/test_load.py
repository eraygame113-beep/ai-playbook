import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;note\nAda;"Berlin; Germany"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "Berlin; Germany"}])

    def test_semicolon_file_with_doubled_quotes(self):
        rows = load_contacts('name;note\nAda;"She said ""hi"""\n')
        self.assertEqual(rows, [{"name": "Ada", "note": 'She said "hi"'}])

    def test_comma_file_with_semicolons_in_values(self):
        rows = load_contacts('name,note\nAda,"Berlin; Germany"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "Berlin; Germany"}])
