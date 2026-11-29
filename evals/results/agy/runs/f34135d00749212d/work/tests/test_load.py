import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nHans;München\n")
        self.assertEqual(rows, [{"name": "Hans", "city": "München"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;note\n"Müller, Hans";"likes; semicolons"\n')
        self.assertEqual(
            rows,
            [{"name": "Müller, Hans", "note": "likes; semicolons"}],
        )
