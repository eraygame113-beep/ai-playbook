import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('name;city\nAda;London\n"Müller, K";Berlin\n')
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "London"}, {"name": "Müller, K", "city": "Berlin"}],
        )

    def test_semicolon_header_with_comma_in_values(self):
        rows = load_contacts("name;note\nAda;hi, there\n")
        self.assertEqual(rows, [{"name": "Ada", "note": "hi, there"}])
