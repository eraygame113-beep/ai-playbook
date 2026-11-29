import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_values(self):
        rows = load_contacts('\nname;city;note\r\nAda;"Berlin; Mitte";"says ""hallo"""\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin; Mitte", "note": 'says "hallo"'}])

    def test_comma_file_with_semicolon_in_data(self):
        rows = load_contacts('name,note\nAda,"hello; world"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "hello; world"}])
