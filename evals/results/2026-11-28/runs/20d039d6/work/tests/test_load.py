import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\r\nAda;London\r\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_quoted(self):
        rows = load_contacts('name;note\nAda;"a;b ""x"""\n')
        self.assertEqual(rows, [{"name": "Ada", "note": 'a;b "x"'}])
