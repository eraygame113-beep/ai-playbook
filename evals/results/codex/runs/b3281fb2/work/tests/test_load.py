import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('\nname;city;note\nAda;Berlin;"Said ""hi""; then left"\n')
        self.assertEqual(
            rows, [{"name": "Ada", "city": "Berlin", "note": 'Said "hi"; then left'}]
        )

    def test_quoted_semicolon_in_comma_header(self):
        rows = load_contacts('name,"city;region"\nAda,"Berlin;Berlin"\n')
        self.assertEqual(rows, [{"name": "Ada", "city;region": "Berlin;Berlin"}])
