import unittest

from importer.load import load_contacts


class LoadTests(unittest.TestCase):
    def test_comma_file(self):
        rows = load_contacts("name,city\nAda,London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_file(self):
        rows = load_contacts("name;city\nAda;London\nGrace;Arlington\n")
        self.assertEqual(
            rows,
            [{"name": "Ada", "city": "London"}, {"name": "Grace", "city": "Arlington"}],
        )

    def test_semicolon_file_quoted_fields(self):
        rows = load_contacts('name;note\n"Müller; Anna";"said ""hi"""\n')
        self.assertEqual(rows, [{"name": "Müller; Anna", "note": 'said "hi"'}])

    def test_comma_in_semicolon_file_is_not_a_separator(self):
        rows = load_contacts("name;city\nAda;London, UK\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London, UK"}])
