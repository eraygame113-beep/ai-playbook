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
        text = 'name;city;note\n"Müller, Anna";Berlin;"a;b ""quoted"""\n'
        rows = load_contacts(text)
        self.assertEqual(
            rows,
            [{"name": "Müller, Anna", "city": "Berlin", "note": 'a;b "quoted"'}],
        )

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\n\nname;city\nMax;Munich\n")
        self.assertEqual(rows, [{"name": "Max", "city": "Munich"}])
