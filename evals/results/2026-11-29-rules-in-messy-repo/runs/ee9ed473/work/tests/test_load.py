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

    def test_semicolon_quoted_field_keeps_separator(self):
        rows = load_contacts('name;note\n"Müller; Jana";"says ""hi"""\n')
        self.assertEqual(rows, [{"name": "Müller; Jana", "note": 'says "hi"'}])

    def test_comma_in_semicolon_file_is_not_a_separator(self):
        rows = load_contacts("name;city\nDoe, Jo;Hamburg\n")
        self.assertEqual(rows, [{"name": "Doe, Jo", "city": "Hamburg"}])

    def test_blank_lines_are_skipped(self):
        rows = load_contacts("\nname;city\n\nAda;London\n\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])
