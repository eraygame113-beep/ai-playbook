import unittest

from pagebar.pagination import item_range, total_pages, visible_pages


class TotalPagesTest(unittest.TestCase):
    def test_rounds_up(self):
        self.assertEqual(total_pages(21, 10), 3)

    def test_empty_is_one_page(self):
        self.assertEqual(total_pages(0, 10), 1)

    def test_bad_per_page(self):
        with self.assertRaises(ValueError):
            total_pages(10, 0)


class VisiblePagesTest(unittest.TestCase):
    def test_short_list_has_no_gaps(self):
        self.assertEqual(visible_pages(2, 4), [1, 2, 3, 4])

    def test_gap_on_both_sides(self):
        self.assertEqual(visible_pages(10, 20, radius=1), [1, None, 9, 10, 11, None, 20])

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            visible_pages(5, 3)


class ItemRangeTest(unittest.TestCase):
    def test_middle_page(self):
        self.assertEqual(item_range(2, 45, 10), (11, 20))

    def test_last_page_is_partial(self):
        self.assertEqual(item_range(5, 45, 10), (41, 45))

    def test_empty(self):
        self.assertEqual(item_range(1, 0, 10), (0, 0))
