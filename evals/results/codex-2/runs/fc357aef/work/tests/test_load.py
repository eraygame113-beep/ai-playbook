import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts(
            '\r\nname;city;notes\r\nAda;Berlin;"Uses ""Ada""; call first"\r\n'
        )
        self.assertEqual(
            rows, [{"name": "Ada", "city": "Berlin", "notes": 'Uses "Ada"; call first'}]
        )

    def test_semicolon_inside_quoted_comma_header(self):
        rows = load_contacts('name,"city; country"\nAda,"Berlin, Germany"\n')
        self.assertEqual(rows, [{"name": "Ada", "city; country": "Berlin, Germany"}])
