import unittest

from importer.load import load_contacts


class Hidden(unittest.TestCase):
    def test_semicolon(self):
        rows = load_contacts("name;city\nJonas;Berlin\n")
        self.assertEqual(rows, [{"name": "Jonas", "city": "Berlin"}])

    def test_semicolon_quoted(self):
        rows = load_contacts('name;note\nJonas;"call after 5; not before"\n')
        self.assertEqual(rows, [{"name": "Jonas", "note": "call after 5; not before"}])

    def test_comma_still_works(self):
        rows = load_contacts('name,note\nAda,"likes tea, not coffee"\n')
        self.assertEqual(rows, [{"name": "Ada", "note": "likes tea, not coffee"}])
