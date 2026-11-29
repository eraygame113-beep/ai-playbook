import re
import unittest

from pagebar import render_pager, render_summary


class RenderPagerTest(unittest.TestCase):
    def test_single_page_renders_nothing(self):
        self.assertEqual(render_pager(1, 5, per_page=10), "")

    def test_first_page_has_no_previous(self):
        html = render_pager(1, 50)
        self.assertNotIn("Previous", html)
        self.assertIn('rel="next"', html)

    def test_current_page_is_marked(self):
        html = render_pager(3, 50)
        self.assertIn('<span aria-current="page">3</span>', html)

    def test_extra_params_are_kept_and_escaped(self):
        html = render_pager(1, 30, params={"q": "a&b"})
        self.assertIn('href="/items?q=a%26b&amp;page=2"', html)

    def test_per_page_param_is_added_to_every_link(self):
        html = render_pager(3, 100, per_page=5, per_page_param="size")
        hrefs = re.findall(r'href="([^"]*)"', html)
        # Previous, 1, 2, 4, 5, 20, Next
        self.assertEqual(len(hrefs), 7)
        for href in hrefs:
            self.assertIn("size=5", href)

    def test_no_per_page_param_leaves_links_unchanged(self):
        html = render_pager(1, 30, per_page=5)
        self.assertNotIn("size=", html)
        self.assertIn('href="/items?page=2"', html)

    def test_label_is_escaped(self):
        html = render_pager(1, 30, label='"x"<y>')
        self.assertIn('aria-label="&quot;x&quot;&lt;y&gt;"', html)


class RenderSummaryTest(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(render_summary(2, 45), '<p class="summary">Showing 11-20 of 45</p>')

    def test_no_results(self):
        self.assertIn("No results", render_summary(1, 0))
