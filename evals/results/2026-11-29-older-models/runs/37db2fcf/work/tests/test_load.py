import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_german(self):
        rows = load_contacts("Name;Stadt;Land\nHans;München;Deutschland\nAnna;Berlin;Deutschland\n")
        self.assertEqual(rows, [
            {"Name": "Hans", "Stadt": "München", "Land": "Deutschland"},
            {"Name": "Anna", "Stadt": "Berlin", "Land": "Deutschland"}
        ])
