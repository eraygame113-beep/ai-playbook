import json
import unittest

from notesapi.handlers import build_app
from notesapi.store import NoteStore


class TagFilterTests(unittest.TestCase):
    def setUp(self):
        self.store = NoteStore()
        self.store.add("report", tags=["work", "urgent"])
        self.store.add("groceries", tags=["home"])
        self.store.add("standup", tags=["work"])
        self.store.add("untagged")
        self.app = build_app(self.store)

    def titles(self, url):
        status, text = self.app.handle("GET", url)
        self.assertEqual(status, 200)
        return [n["title"] for n in json.loads(text)["notes"]]

    def test_filters_by_tag(self):
        self.assertEqual(self.titles("/notes?tag=work"), ["report", "standup"])
        self.assertEqual(self.titles("/notes?tag=home"), ["groceries"])

    def test_unknown_tag_gives_empty_list(self):
        self.assertEqual(self.titles("/notes?tag=nope"), [])

    def test_without_tag_returns_everything(self):
        self.assertEqual(len(self.titles("/notes")), 4)

    def test_tag_match_is_exact(self):
        self.assertEqual(self.titles("/notes?tag=wor"), [])


if __name__ == "__main__":
    unittest.main()
