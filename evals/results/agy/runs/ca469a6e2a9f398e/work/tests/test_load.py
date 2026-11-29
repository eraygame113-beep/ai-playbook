import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('name;city;note\nAda;Berlin;"likes; semicolons"\n')
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "Berlin", "note": "likes; semicolons"}],
        )
