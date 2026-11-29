import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('name;city\n"Müller, Max";München\n')
        self.assertEqual(rows, [{"name": "Müller, Max", "city": "München"}])

    def test_semicolon_file_with_quoted_semicolon_and_doubled_quotes(self):
        rows = load_contacts('name;note\nAda;"hi; ""friend"""\n')
        self.assertEqual(rows, [{"name": "Ada", "note": 'hi; "friend"'}])

    def test_empty_file(self):
        self.assertEqual(load_contacts(""), [])
