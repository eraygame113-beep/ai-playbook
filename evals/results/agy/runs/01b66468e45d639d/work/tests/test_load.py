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
        rows = load_contacts('name;address\n"Müller, Max";"Hauptstr. 1; Berlin"\n')
        self.assertEqual(
            rows,
            [{"name": "Müller, Max", "address": "Hauptstr. 1; Berlin"}],
        )

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\nname;city\nAnna;München\n")
        self.assertEqual(rows, [{"name": "Anna", "city": "München"}])
