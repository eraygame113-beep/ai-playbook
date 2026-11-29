import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nMax;Berlin\n")
        self.assertEqual(rows, [{"name": "Max", "city": "Berlin"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\n"Müller, Max";München;"likes ""csv""; commas"\n')
        self.assertEqual(
            rows,
            [{"name": "Müller, Max", "city": "München", "note": 'likes "csv"; commas'}],
        )
