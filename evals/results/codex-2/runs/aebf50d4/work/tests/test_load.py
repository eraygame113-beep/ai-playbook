import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields_and_leading_blank_line(self):
        rows = load_contacts('\nname;city;note\nAda;Berlin;"She said ""Hallo""; then left"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "note": 'She said "Hallo"; then left'}])

    def test_comma_file_with_quoted_semicolon_in_header(self):
        rows = load_contacts('name,"city; region"\nAda,London\n')
        self.assertEqual(rows, [{"name": "Ada", "city; region": "London"}])
