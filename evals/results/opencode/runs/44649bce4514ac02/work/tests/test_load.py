import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;Berlin\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin"}])

    def test_semicolon_file_with_quoted_field(self):
        rows = load_contacts('name;address\nAda;"Berlin; Mitte"\n')
        self.assertEqual(rows, [{"name": "Ada", "address": "Berlin; Mitte"}])
