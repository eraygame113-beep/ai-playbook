import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\r\nname;city;note\r\nAda;Berlin;"A; B, ""C"""\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "note": 'A; B, "C"'}])

    def test_comma_file_with_quoted_semicolon_in_header(self):
        rows = load_contacts('"name;alias",city\nAda,London\n')
        self.assertEqual(rows, [{"name;alias": "Ada", "city": "London"}])
