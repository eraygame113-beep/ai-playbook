import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nHans;Berlin\n")
        self.assertEqual(rows, [{"name": "Hans", "city": "Berlin"}])

    def test_semicolon_file_with_quotes(self):
        rows = load_contacts('name;city\n"Schmidt, Klaus";München\n')
        self.assertEqual(rows, [{"name": "Schmidt, Klaus", "city": "München"}])
