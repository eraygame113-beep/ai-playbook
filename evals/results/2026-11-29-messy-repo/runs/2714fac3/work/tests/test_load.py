import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_comma(self):
        rows = load_contacts('name;city\n"Müller, Eva";Berlin\n')
        self.assertEqual(rows, [{"name": "Müller, Eva", "city": "Berlin"}])

    def test_semicolon_file_with_crlf(self):
        rows = load_contacts("name;city\r\nAda;London\r\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])
