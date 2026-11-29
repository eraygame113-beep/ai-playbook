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
        rows = load_contacts('name;city\n"Müller, Hans";"Frankfurt; Main"\n"O""Connor";Munich\n')
        self.assertEqual(
            rows,
            [
                {"name": "Müller, Hans", "city": "Frankfurt; Main"},
                {"name": 'O"Connor', "city": "Munich"},
            ],
        )

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\nname;city\nErika;Hamburg\n")
        self.assertEqual(rows, [{"name": "Erika", "city": "Hamburg"}])
