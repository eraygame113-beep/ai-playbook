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
        text = 'name;city;note\n"Müller, Anna";München;"likes ""a;b"""\n'
        rows = load_contacts(text)
        self.assertEqual(
            rows,
            [{"name": "Müller, Anna", "city": "München", "note": 'likes "a;b"'}],
        )

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\n\nname;city\nMax;Hamburg\n")
        self.assertEqual(rows, [{"name": "Max", "city": "Hamburg"}])
