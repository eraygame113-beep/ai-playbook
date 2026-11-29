import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\r\n"Müller; Ada";Berlin;"Said ""Hallo""\r\nagain"\r\n')
        self.assertEqual(rows, [{"name": "Müller; Ada", "city": "Berlin", "note": 'Said "Hallo"\r\nagain'}])

    def test_semicolon_file_with_empty_fields_and_blank_lines(self):
        rows = load_contacts('\nname;city;note\nAda;;\n\nBob;Bonn;last')
        self.assertEqual(rows, [
            {"name": "Ada", "city": "", "note": ""},
            {"name": "Bob", "city": "Bonn", "note": "last"},
        ])
