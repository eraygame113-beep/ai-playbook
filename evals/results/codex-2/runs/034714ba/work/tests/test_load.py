import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\nAda;Berlin;"hello; ""world"""\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "note": 'hello; "world"'}])

    def test_semicolon_file_with_empty_fields_and_blank_lines(self):
        rows = load_contacts('\nname;city;note\nAda;;\n\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "", "note": ""}])

    def test_comma_file_with_semicolon_in_body(self):
        rows = load_contacts('name,note\nAda,hello; world\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "hello; world"}])
