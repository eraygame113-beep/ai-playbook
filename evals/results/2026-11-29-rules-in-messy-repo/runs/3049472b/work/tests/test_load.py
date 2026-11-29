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

    def test_semicolon_file_with_bom(self):
        rows = load_contacts("﻿name;city\nAda;London\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_semicolon_quoted_fields(self):
        rows = load_contacts('name;note\n"Müller; Hans";"say ""hi"""\n')
        self.assertEqual(rows, [{"name": "Müller; Hans", "note": 'say "hi"'}])

    def test_comma_file_with_semicolon_in_quoted_header_field(self):
        rows = load_contacts('name,"a;b"\nAda,1\n')
        self.assertEqual(rows, [{"name": "Ada", "a;b": "1"}])
