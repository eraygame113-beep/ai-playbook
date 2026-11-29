import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quotes_and_empty_fields(self):
        rows = load_contacts('\nname;city;note\r\n"Ada; A.";"Berlin, Germany";"said ""hello"""\r\nBob;;\r\n')
        self.assertEqual(rows, [
            {"name": "Ada; A.", "city": "Berlin, Germany", "note": 'said "hello"'},
            {"name": "Bob", "city": "", "note": ""},
        ])

    def test_comma_file_with_semicolon_in_body(self):
        self.assertEqual(load_contacts('name,note\nAda,"one; two"\n'),
                         [{"name": "Ada", "note": "one; two"}])
