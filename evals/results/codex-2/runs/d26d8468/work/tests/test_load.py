import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;city;note\r\nAda;"Berlin; Mitte";"Said ""hello"", then left"\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin; Mitte", "note": 'Said "hello", then left'}])

    def test_comma_file_with_semicolon_in_body(self):
        rows = load_contacts('name,city\nAda,"London; UK"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "London; UK"}])
