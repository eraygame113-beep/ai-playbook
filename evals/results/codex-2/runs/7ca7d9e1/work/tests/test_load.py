import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('\r\nname;city;notes\r\nAda;Berlin;"A; B, ""C"""\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "notes": 'A; B, "C"'}])

    def test_comma_file_with_semicolon_in_quoted_header(self):
        rows = load_contacts('name,"city; region"\nAda,Berlin\n')
        self.assertEqual(rows, [{"name": "Ada", "city; region": "Berlin"}])
