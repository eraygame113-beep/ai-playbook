import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nGrace;Berlin\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "London"}, {"name": "Grace", "city": "Berlin"}],
        )

    def test_semicolon_file_with_comma_in_field(self):
        rows = load_contacts('name;city\n"Ada";"London, UK"\n')
        self.assertEqual(rows, [{"name": "Ada", "city": "London, UK"}])

    def test_comma_in_data_with_semicolon_header(self):
        rows = load_contacts("name;note\nAda;a,b\n")
        self.assertEqual(rows, [{"name": "Ada", "note": "a,b"}])
