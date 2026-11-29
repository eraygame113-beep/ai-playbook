import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts('\nname;address;notes\nAda;"Main St; 5";"Said ""hallo"""\n')
        self.assertEqual(rows, [{"name": "Ada", "address": "Main St; 5", "notes": 'Said "hallo"'}])

    def test_quoted_semicolon_in_comma_header(self):
        rows = load_contacts('name,"city;region"\nAda,London\n')
        self.assertEqual(rows, [{"name": "Ada", "city;region": "London"}])
