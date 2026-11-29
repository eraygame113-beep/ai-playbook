import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_values(self):
        rows = load_contacts('name;city;note\r\nAda;Berlin;"hello; ""world"""\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "note": 'hello; "world"'}])

    def test_semicolon_file_with_multiline_and_empty_fields(self):
        rows = load_contacts('\nname;note;city\nAda;"first\nsecond";\n\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "first\nsecond", "city": ""}])

    def test_comma_file_with_semicolon_in_body(self):
        rows = load_contacts('name,note\nAda,"hello; world"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "hello; world"}])
