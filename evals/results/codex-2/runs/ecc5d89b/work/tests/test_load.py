import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;city;note\r\nAda;"Berlin; Mitte";"Said ""Hallo"""\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin; Mitte", "note": 'Said "Hallo"'}])

    def test_semicolon_file_with_empty_fields(self):
        rows = load_contacts('name;city;note\nAda;;\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "", "note": ""}])
