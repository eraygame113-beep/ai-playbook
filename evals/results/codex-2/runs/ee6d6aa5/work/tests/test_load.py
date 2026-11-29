import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;city;note\r\nAda;"Berlin; Mitte";"says ""hello"""\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin; Mitte", "note": 'says "hello"'}])

    def test_semicolon_file_with_empty_fields_and_commas(self):
        rows = load_contacts('name;city;note\nAda;;"Berlin, Germany"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "", "note": "Berlin, Germany"}])

    def test_semicolon_in_comma_file_body_does_not_change_format(self):
        rows = load_contacts('name,note\nAda,"one; two"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "one; two"}])
