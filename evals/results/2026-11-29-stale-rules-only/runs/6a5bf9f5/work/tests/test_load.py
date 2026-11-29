import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;stadt\nAda;Berlin\nBen;München\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "stadt": "Berlin"}, {"name": "Ben", "stadt": "München"}],
        )

    def test_semicolon_quoted_field_keeps_separator(self):
        rows = load_contacts('name;notiz\n"Ada; Lovelace";"sagt ""hi"""\n')
        self.assertEqual(rows, [{"name": "Ada; Lovelace", "notiz": 'sagt "hi"'}])

    def test_comma_inside_semicolon_file_is_not_split(self):
        rows = load_contacts("name;adresse\nAda;London, UK\n")
        self.assertEqual(rows, [{"name": "Ada", "adresse": "London, UK"}])

    def test_empty_input(self):
        self.assertEqual(load_contacts(""), [])
