import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('\r\nname;city\r\n"Ada ""A""";"Berlin; Mitte"\r\n')
        self.assertEqual(rows, [{"name": 'Ada "A"', "city": "Berlin; Mitte"}])

    def test_quoted_semicolon_in_comma_header(self):
        rows = load_contacts('name,"city; district"\nAda,Berlin\n')
        self.assertEqual(rows, [{"name": "Ada", "city; district": "Berlin"}])
