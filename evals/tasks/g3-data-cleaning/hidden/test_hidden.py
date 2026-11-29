import unittest

from rowclean.normalize import normalize_date
from rowclean.report import clean_csv
from rowclean.validate import clean_row


class DotDateTests(unittest.TestCase):
    def test_dot_format_normalized(self):
        self.assertEqual(normalize_date("05.03.2021"), "2021-03-05")
        self.assertEqual(normalize_date(" 31.12.1999 "), "1999-12-31")

    def test_dot_format_invalid_day(self):
        self.assertIsNone(normalize_date("31.02.2021"))
        self.assertIsNone(normalize_date("2021.03.05"))

    def test_existing_formats_still_work(self):
        self.assertEqual(normalize_date("2021-03-05"), "2021-03-05")
        self.assertEqual(normalize_date("05/03/2021"), "2021-03-05")

    def test_row_with_dot_date_has_no_problem(self):
        cleaned, problems = clean_row(
            {"name": "a b", "email": "a@b.co", "phone": "5551234567", "birthdate": "05.03.2021"}
        )
        self.assertEqual(problems, [])
        self.assertEqual(cleaned["birthdate"], "2021-03-05")

    def test_csv_with_dot_date(self):
        text = "name,email,phone,birthdate\nann lee,ann@x.org,555-123-4567,05.03.2021\n"
        rows, problems = clean_csv(text)
        self.assertEqual(problems, [])
        self.assertEqual(rows[0]["birthdate"], "2021-03-05")


if __name__ == "__main__":
    unittest.main()
