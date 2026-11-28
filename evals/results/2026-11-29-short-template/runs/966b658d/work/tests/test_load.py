import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nGrace;Arlington\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "London"}, {"name": "Grace", "city": "Arlington"}],
        )

    def test_semicolon_quoted_field_with_comma(self):
        rows = load_contacts('name;city\n"Lovelace, Ada";London\n')
        self.assertEqual(rows, [{"name": "Lovelace, Ada", "city": "London"}])
