import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_multiple_rows(self):
        text = "name;city\nAda;London\nBob;Paris\n"
        rows = load_contacts(text)
        self.assertEqual(rows, [
            {"name": "Ada", "city": "London"},
            {"name": "Bob", "city": "Paris"},
        ])
