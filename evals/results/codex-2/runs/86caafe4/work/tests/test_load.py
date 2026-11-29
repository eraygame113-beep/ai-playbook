import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('\nname;city;note\r\nAda;"Frankfurt, Hessen";"She said ""Hallo""; then left"\r\n')
        self.assertEqual(rows, [{
            "name": "Ada",
            "city": "Frankfurt, Hessen",
            "note": 'She said "Hallo"; then left',
        }])

    def test_comma_file_with_quoted_semicolon_in_header(self):
        rows = load_contacts('name,"city;region"\nAda,London\n')
        self.assertEqual(rows, [{"name": "Ada", "city;region": "London"}])
