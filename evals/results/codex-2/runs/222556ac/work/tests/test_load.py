import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts(
            '\nname;city;note\r\nAda;Berlin;"hello; ""world"""\r\n'
            'Grace;"Frankfurt, Germany";\r\n'
        )
        self.assertEqual(rows, [
            {"name": "Ada", "city": "Berlin", "note": 'hello; "world"'},
            {"name": "Grace", "city": "Frankfurt, Germany", "note": ""},
        ])
