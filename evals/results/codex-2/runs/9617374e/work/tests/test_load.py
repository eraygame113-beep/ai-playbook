import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;Berlin\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin"}])

    def test_semicolon_file_with_quoted_delimiter_and_escaped_quote(self):
        rows = load_contacts('name;note\nAda;"Berlin; Germany, she said ""hello"""\n')
        self.assertEqual(rows, [{"name": "Ada", "note": 'Berlin; Germany, she said "hello"'}])
