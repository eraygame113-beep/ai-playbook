import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;Berlin\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Berlin"}])

    def test_semicolon_file_with_quotes_and_commas(self):
        text = 'name;note\n"Müller, Anna";"say ""hi""; ok"\n'
        rows = load_contacts(text)
        self.assertEqual(rows, [{"name": "Müller, Anna", "note": 'say "hi"; ok'}])

    def test_semicolon_file_with_leading_blank_line(self):
        rows = load_contacts("\n\nname;city\nAda;Munich\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "Munich"}])
