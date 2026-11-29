import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nBjörn;Köln\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"},
                                {"name": "Björn", "city": "Köln"}])

    def test_semicolon_quoted(self):
        rows = load_contacts('name;note\r\n"Ada; L.";"say ""hi""\nbye"\r\n')
        self.assertEqual(rows, [{"name": "Ada; L.", "note": 'say "hi"\nbye'}])
