import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_comma_in_values(self):
        rows = load_contacts('name;city\n"Lovelace, Ada";London\n')
        self.assertEqual(rows, [{"name": "Lovelace, Ada", "city": "London"}])
