import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nAlan;Berlin\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "London"}, {"name": "Alan", "city": "Berlin"}],
        )

    def test_semicolon_file_with_quoted_comma(self):
        rows = load_contacts('name;city\n"Lovelace, Ada";London\n')
        self.assertEqual(rows, [{"name": "Lovelace, Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_comma_in_second_column(self):
        rows = load_contacts('name;city\nAda;"London, UK"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "London, UK"}])
