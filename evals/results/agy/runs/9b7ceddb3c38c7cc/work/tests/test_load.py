import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nMax;Berlin\n")
        self.assertEqual(rows, [{"name": "Max", "city": "Berlin"}])

    def test_semicolon_file_with_quotes_and_commas(self):
        rows = load_contacts('name;city;note\n"Müller, Anna";München;"likes ""tea""; coffee"\n')
        self.assertEqual(
            rows,
            [{"name": "Müller, Anna", "city": "München", "note": 'likes "tea"; coffee'}],
        )

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\nname;city\nMax;Hamburg\n")
        self.assertEqual(rows, [{"name": "Max", "city": "Hamburg"}])
