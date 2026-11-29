import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nBob;Berlin\n")
        self.assertEqual(rows, [
            {"name": "Ada", "city": "London"},
            {"name": "Bob", "city": "Berlin"},
        ])

    def test_semicolon_file_with_comma_in_quoted_field(self):
        rows = load_contacts('name;address\nAda;"1 Main St, Apt 2"\n')
        self.assertEqual(rows, [{"name": "Ada", "address": "1 Main St, Apt 2"}])

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\nname;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])
