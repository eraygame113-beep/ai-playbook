import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('\nname;city\r\n"Müller; Ada";"Berlin, Mitte"\r\n')
        self.assertEqual(rows, [{"name": "Müller; Ada", "city": "Berlin, Mitte"}])

    def test_comma_header_with_quoted_semicolon(self):
        rows = load_contacts('"name; alias",city\nAda,Berlin\n')
        self.assertEqual(rows, [{"name; alias": "Ada", "city": "Berlin"}])
