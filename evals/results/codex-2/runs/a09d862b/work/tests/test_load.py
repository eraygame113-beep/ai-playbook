import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;city;note\nAda;"Berlin; Mitte";"said ""hello"""\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin; Mitte", "note": 'said "hello"'}])

    def test_semicolon_file_with_empty_fields_and_commas(self):
        rows = load_contacts("name;city;note\nAda;;Berlin, Germany\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "", "note": "Berlin, Germany"}])
