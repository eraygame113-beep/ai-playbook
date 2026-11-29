import unittest
from html import unescape
from urllib.parse import parse_qs, urlsplit
import re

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
        params = {"q": "search", "size": "old"}
        html = render_pager(3, 50, per_page=10, params=params, per_page_param="size")
        urls = re.findall(r'href="([^"]+)"', html)
        self.assertEqual(len(urls), 6)
        for url in urls:
            query = parse_qs(urlsplit(unescape(url)).query)
            self.assertEqual(query["size"], ["10"])
            self.assertEqual(query["q"], ["search"])
            self.assertIn("page", query)
        self.assertEqual(params["size"], "old")

    def test_label_is_escaped(self):
        html = render_pager(1, 30, label='"x"<y>')
        self.assertIn('aria-label="&quot;x&quot;&lt;y&gt;"', html)


class RenderSummaryTest(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(render_summary(2, 45), '<p class="summary">Showing 11-20 of 45</p>')

    def test_no_results(self):
        self.assertIn("No results", render_summary(1, 0))
