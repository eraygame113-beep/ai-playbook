import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\n"Ada; B.";Berlin;"said ""hello"""\n')
        self.assertEqual(rows, [{"name": "Ada; B.", "city": "Berlin", "note": 'said "hello"'}])

    def test_commas_in_semicolon_file(self):
        rows = load_contacts("name;city\nAda;Frankfurt, Germany\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Frankfurt, Germany"}])
