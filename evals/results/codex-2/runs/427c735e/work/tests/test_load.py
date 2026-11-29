import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;city;note\n"Ada; Jr.";Berlin;"says ""hello"""\n\n')
        self.assertEqual(rows, [{"name": "Ada; Jr.", "city": "Berlin", "note": 'says "hello"'}])
