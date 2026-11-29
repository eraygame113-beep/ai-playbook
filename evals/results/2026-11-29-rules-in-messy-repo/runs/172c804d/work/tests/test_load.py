import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_quoted_field_with_semicolon(self):
        rows = load_contacts('name;city\n"Ada";"London; UK"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "London; UK"}])

    def test_semicolon_file_with_comma_in_value(self):
        rows = load_contacts("name;city\nAda;Berlin, DE\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin, DE"}])
