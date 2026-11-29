import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;address\nAda;"Berlin, Mitte; Haus ""A"""\n')
        self.assertEqual(rows, [{"name": "Ada", "address": 'Berlin, Mitte; Haus "A"'}])

    def test_comma_file_with_quoted_semicolon_in_header(self):
        rows = load_contacts('name,"city; region"\nAda,Berlin\n')
        self.assertEqual(rows, [{"name": "Ada", "city; region": "Berlin"}])
