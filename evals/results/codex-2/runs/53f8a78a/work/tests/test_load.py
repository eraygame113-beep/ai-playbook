import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London; UK\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London; UK"}])

    def test_semicolon_file(self):
        rows = load_contacts('\nname;city;note\nAda;Berlin;"Uses ""quotes""; keeps commas, too"\n')
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "Berlin", "note": 'Uses "quotes"; keeps commas, too'}],
        )
