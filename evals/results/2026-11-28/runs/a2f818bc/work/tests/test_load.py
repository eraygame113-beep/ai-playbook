import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;stadt\nAda;Berlin\nBen;Köln\n")
        self.assertEqual(rows, [
            {"name": "Ada", "stadt": "Berlin"},
            {"name": "Ben", "stadt": "Köln"},
        ])

    def test_semicolon_file_with_commas_in_values(self):
        rows = load_contacts('name;city\n"Ada, Lovelace";"London, UK"\n')
        self.assertEqual(rows, [{"name": "Ada, Lovelace", "city": "London, UK"}])
