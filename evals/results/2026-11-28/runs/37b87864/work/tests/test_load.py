import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;stadt\nAda;Berlin\nKurt;München\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "stadt": "Berlin"}, {"name": "Kurt", "stadt": "München"}],
        )

    def test_semicolon_file_with_quoted_comma_in_field(self):
        rows = load_contacts('name;note\nAda;"London, UK"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "London, UK"}])

    def test_comma_in_data_does_not_switch_separator(self):
        rows = load_contacts("name;note\nAda;a,b\n")
        self.assertEqual(rows, [{"name": "Ada", "note": "a,b"}])
