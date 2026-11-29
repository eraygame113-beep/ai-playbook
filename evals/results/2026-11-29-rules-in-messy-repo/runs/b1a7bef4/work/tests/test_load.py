import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;München\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "München"}])

    def test_semicolon_file_quoted_field(self):
        rows = load_contacts('name;note\nAda;"a;b"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "a;b"}])
