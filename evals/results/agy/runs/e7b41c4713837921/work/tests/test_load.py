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
        rows = load_contacts('name;note\n"Müller, Max";"likes ""CSV""; uses ;"\n')
        self.assertEqual(
            rows,
            [{"name": "Müller, Max", "note": 'likes "CSV"; uses ;'}],
        )

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\nname;city\nAnna;Munich\n")
        self.assertEqual(rows, [{"name": "Anna", "city": "Munich"}])
