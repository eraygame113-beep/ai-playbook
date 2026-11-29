import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file_with_quoted_fields(self):
        rows = load_contacts('name;city;note\n"Müller; Anna";Berlin;"Said ""hello"""\n')
        self.assertEqual(rows, [{"name": "Müller; Anna", "city": "Berlin", "note": 'Said "hello"'}])
