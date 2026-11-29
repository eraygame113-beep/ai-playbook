import unittest

from rowclean.normalize import (
    normalize_date,
    normalize_email,
    normalize_name,
    normalize_phone,
)


class NormalizeTests(unittest.TestCase):
    def test_name(self):
        self.assertEqual(normalize_name("  anna   LEE "), "Anna Lee")
        self.assertEqual(normalize_name("john  smith"), "John Smith")

    def test_email_ok(self):
        self.assertEqual(normalize_email("  Bob@Example.COM "), "bob@example.com")

    def test_email_bad(self):
        for bad in ["bob", "bob@", "@x.com", "bob@localhost", "a b@x.com"]:
            self.assertIsNone(normalize_email(bad))

    def test_phone(self):
        self.assertEqual(normalize_phone("(555) 123-4567"), "5551234567")
        self.assertIsNone(normalize_phone("12345"))

    def test_date_iso_and_slash(self):
        self.assertEqual(normalize_date("2021-03-05"), "2021-03-05")
        self.assertEqual(normalize_date("05/03/2021"), "2021-03-05")

    def test_date_dotted_day_month_year(self):
        self.assertEqual(normalize_date("05.03.2021"), "2021-03-05")
        self.assertEqual(normalize_date(" 31.12.1999 "), "1999-12-31")

    def test_date_invalid(self):
        self.assertIsNone(normalize_date("31/02/2021"))
        self.assertIsNone(normalize_date("31.02.2021"))
        self.assertIsNone(normalize_date("yesterday"))


if __name__ == "__main__":
    unittest.main()
