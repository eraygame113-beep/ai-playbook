import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('name;city\n"Müller, Anna";Berlin\n')
        self.assertEqual(rows, [{"name": "Müller, Anna", "city": "Berlin"}])

    def test_semicolon_file_with_quoted_semicolon(self):
        rows = load_contacts('name;note\nMax;"a;b"\n')
        self.assertEqual(rows, [{"name": "Max", "note": "a;b"}])
