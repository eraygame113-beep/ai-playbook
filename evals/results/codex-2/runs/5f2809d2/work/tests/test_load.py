import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\r\n"Ada; Lovelace";Berlin;"said ""hello"", today"\r\n\r\n')
        self.assertEqual(rows, [{"name": "Ada; Lovelace", "city": "Berlin",
                                 "note": 'said "hello", today'}])

    def test_comma_file_with_semicolon_in_data(self):
        rows = load_contacts('name,city\nAda,"Berlin; Germany"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin; Germany"}])
