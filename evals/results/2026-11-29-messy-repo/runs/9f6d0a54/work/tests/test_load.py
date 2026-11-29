import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_comma_in_value(self):
        rows = load_contacts("Name;Stadt\nMüller, Hans;Köln\n")
        self.assertEqual(rows, [{"Name": "Müller, Hans", "Stadt": "Köln"}])

    def test_semicolon_file_skips_leading_blank_lines(self):
        rows = load_contacts("\n\nname;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])
