import unittest

from rowclean.report import clean_csv, format_report
from rowclean.validate import clean_row

GOOD = "name,email,phone,birthdate\n jane  doe ,Jane@Mail.com,555-123-4567,1990-01-02\n"
BAD = "name,email,phone,birthdate\nbob,not-an-email,,02/01/1990\n"


class CleanRowTests(unittest.TestCase):
    def test_good_row(self):
        cleaned, problems = clean_row(
            {"name": "jane doe", "email": "J@x.org", "phone": "5551234567", "birthdate": "1990-01-02"}
        )
        self.assertEqual(problems, [])
        self.assertEqual(cleaned["name"], "Jane Doe")

    def test_missing_field(self):
        _, problems = clean_row({"name": "x"})
        self.assertIn("email: missing", problems)


class CsvTests(unittest.TestCase):
    def test_clean_csv_good(self):
        rows, problems = clean_csv(GOOD)
        self.assertEqual(problems, [])
        self.assertEqual(rows[0]["email"], "jane@mail.com")
        self.assertEqual(rows[0]["phone"], "5551234567")

    def test_clean_csv_bad_lines(self):
        rows, problems = clean_csv(BAD)
        self.assertEqual(len(rows), 1)
        self.assertEqual([line for line, _ in problems], [2, 2])
        self.assertEqual(rows[0]["birthdate"], "1990-01-02")

    def test_format_report(self):
        self.assertEqual(format_report([]), "No problems found.")
        text = format_report([(2, "email: missing")])
        self.assertIn("line 2: email: missing", text)
        self.assertTrue(text.endswith("1 problem(s) found."))


if __name__ == "__main__":
    unittest.main()
