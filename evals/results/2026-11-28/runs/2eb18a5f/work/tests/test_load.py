import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nBerta;Berlin\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "London"}, {"name": "Berta", "city": "Berlin"}],
        )

    def test_semicolon_file_with_commas_in_values(self):
        rows = load_contacts('name;notes\n"Müller, Anna";"a, b"\n')
        self.assertEqual(rows, [{"name": "Müller, Anna", "notes": "a, b"}])

    def test_semicolon_file_doubled_quotes(self):
        rows = load_contacts('name;note\n"Ada";"say ""hi"""\n')
        self.assertEqual(rows, [{"name": "Ada", "note": 'say "hi"'}])

    def test_semicolon_file_skips_blank_lines(self):
        rows = load_contacts("name;city\n\nAda;London\n\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_comma_header_with_semicolon_in_value_uses_comma(self):
        rows = load_contacts('name,city\n"Ada";x,London\n')
        self.assertEqual(rows, [{"name": "Ada;x", "city": "London"}])
