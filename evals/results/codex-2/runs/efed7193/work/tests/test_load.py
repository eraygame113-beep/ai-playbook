import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city;email\nAda;Berlin;ada@example.com\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin", "email": "ada@example.com"}])

    def test_semicolon_quoted_fields(self):
        rows = load_contacts('name;note;city\n"Ada; A.";"said ""hello"", again";\n')
        self.assertEqual(rows, [{"name": "Ada; A.", "note": 'said "hello", again', "city": ""}])

    def test_semicolon_in_body_does_not_change_comma_format(self):
        rows = load_contacts('name,note\nAda,"hello; world"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "hello; world"}])
