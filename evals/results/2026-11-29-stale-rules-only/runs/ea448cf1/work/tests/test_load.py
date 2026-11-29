import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;Koeln\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Koeln"}])

    def test_semicolon_file_with_quoted_comma(self):
        rows = load_contacts('name;note\nAda;"a, b"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "a, b"}])
