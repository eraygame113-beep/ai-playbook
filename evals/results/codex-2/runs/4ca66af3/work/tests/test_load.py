import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\r\nAda;Berlin;"Hello; ""world"""\r\n\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "note": 'Hello; "world"'}])

    def test_comma_file_with_semicolon_in_data(self):
        rows = load_contacts('name,note\nAda,"one; two"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "one; two"}])
