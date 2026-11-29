import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\n"Müller; Anna";Berlin;"says ""Hallo"""\n')
        self.assertEqual(rows, [{"name": "Müller; Anna", "city": "Berlin",
                                 "note": 'says "Hallo"'}])

    def test_semicolon_file_with_empty_fields_and_blank_lines(self):
        rows = load_contacts('\nname;city;note\r\nAda;;\r\n\r\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "", "note": ""}])
