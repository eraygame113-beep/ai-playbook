import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;stadt\nAda;Berlin\nKarl;München\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "stadt": "Berlin"}, {"name": "Karl", "stadt": "München"}],
        )

    def test_semicolon_file_with_quoted_comma(self):
        rows = load_contacts('name;note\nAda;"London, UK"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "London, UK"}])

    def test_comma_value_in_semicolon_file_is_kept(self):
        rows = load_contacts("name;city\nAda,B;London\n")
        self.assertEqual(rows, [{"name": "Ada,B", "city": "London"}])
