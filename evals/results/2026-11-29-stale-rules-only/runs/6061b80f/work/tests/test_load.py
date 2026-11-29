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

    def test_semicolon_quoted_field_with_comma_and_doubled_quote(self):
        rows = load_contacts('name;note\n"Müller, Anna";"said ""hi"""\n')
        self.assertEqual(rows, [{"name": "Müller, Anna", "note": 'said "hi"'}])

    def test_semicolon_file_with_crlf_and_bom(self):
        rows = load_contacts("﻿name;city\r\nAda;London\r\n")
        self.assertEqual(rows, [{"name": "Ada", "city": "London"}])

    def test_comma_in_semicolon_data_stays_in_field(self):
        rows = load_contacts("name;amount\nAda;1,5\n")
        self.assertEqual(rows, [{"name": "Ada", "amount": "1,5"}])
