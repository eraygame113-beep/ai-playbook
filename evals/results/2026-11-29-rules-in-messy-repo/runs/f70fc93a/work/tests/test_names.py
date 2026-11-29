import unittest

from app.names import clean_name


class NameTests(unittest.TestCase):
    def test_spaces(self):
        self.assertEqual(clean_name("  ada   lovelace "), "Ada Lovelace")
