import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('\nname;city\r\n"Ada; Grace";Berlin\r\n')
        self.assertEqual(rows, [{"name": "Ada; Grace", "city": "Berlin"}])

    def test_comma_file_with_quoted_semicolon_in_header(self):
        rows = load_contacts('"name; alias",city\nAda,London\n')
        self.assertEqual(rows, [{"name; alias": "Ada", "city": "London"}])
