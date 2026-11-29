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

    def test_per_page_param_is_in_every_link(self):
        html = render_pager(2, 30, per_page=5, per_page_param="size")
        links = [part.split('"', 1)[0] for part in html.split('href="')[1:]]
        self.assertTrue(links)
        self.assertTrue(all("size=5" in link for link in links))
        self.assertIn("page=1", links[0])
        self.assertIn("page=3", links[-1])

    def test_label_is_escaped(self):
        html = render_pager(1, 30, label='"x"<y>')
        self.assertIn('aria-label="&quot;x&quot;&lt;y&gt;"', html)


class RenderSummaryTest(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(render_summary(2, 45), '<p class="summary">Showing 11-20 of 45</p>')

    def test_no_results(self):
        self.assertIn("No results", render_summary(1, 0))
