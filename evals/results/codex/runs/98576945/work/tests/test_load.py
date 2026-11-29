import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\r\nname;city;notes\r\nAda;Berlin;"Says ""Hallo""; likes tea, too"\r\n')
        self.assertEqual(
            rows, [{"name": "Ada", "city": "Berlin", "notes": 'Says "Hallo"; likes tea, too'}]
        )

    def test_comma_file_with_quoted_semicolon_in_header(self):
        rows = load_contacts('name,"city; region"\nAda,"Berlin; Berlin"\n')
        self.assertEqual(rows, [{"name": "Ada", "city; region": "Berlin; Berlin"}])
