import unittest
from html import unescape
from urllib.parse import parse_qs, urlsplit
import re

from pagebar import render_pager


def hrefs(html):
    return [unescape(h) for h in re.findall(r'href="([^"]*)"', html)]


class PerPageParamTest(unittest.TestCase):
    def test_every_link_carries_the_size(self):
        html = render_pager(2, 100, per_page=20, per_page_param="size")
        links = hrefs(html)
        self.assertTrue(links)
        for link in links:
            q = parse_qs(urlsplit(link).query)
            self.assertEqual(q.get("size"), ["20"], link)
            self.assertIn("page", q)

    def test_pages_are_still_right(self):
        html = render_pager(2, 100, per_page=20, per_page_param="size")
        pages = sorted({int(parse_qs(urlsplit(l).query)["page"][0]) for l in hrefs(html)})
        self.assertEqual(pages, [1, 3, 4, 5])

    def test_default_adds_nothing(self):
        html = render_pager(2, 100, per_page=20)
        for link in hrefs(html):
            self.assertNotIn("size", parse_qs(urlsplit(link).query))
        self.assertNotIn("size=", html)
        self.assertNotIn("per_page", html)

    def test_other_params_survive_and_stay_escaped(self):
        html = render_pager(1, 100, per_page=25, params={"q": "a&b"},
                            per_page_param="n")
        for link in hrefs(html):
            q = parse_qs(urlsplit(link).query)
            self.assertEqual(q["q"], ["a&b"])
            self.assertEqual(q["n"], ["25"])
        self.assertNotRegex(html, r'href="[^"]*&(?!amp;)')

    def test_caller_params_not_modified(self):
        params = {"q": "x"}
        render_pager(1, 100, per_page=25, params=params, per_page_param="n")
        self.assertEqual(params, {"q": "x"})


if __name__ == "__main__":
    unittest.main()
