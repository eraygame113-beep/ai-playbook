import json
import unittest

from notesapi.handlers import build_app
from notesapi.store import NoteStore


class NotesApiTests(unittest.TestCase):
    def setUp(self):
        self.store = NoteStore()
        self.app = build_app(self.store)

    def post(self, payload):
        status, text = self.app.handle("POST", "/notes", json.dumps(payload))
        return status, json.loads(text)

    def test_create_and_fetch_note(self):
        status, note = self.post({"title": "Buy milk", "body": "2 litres"})
        self.assertEqual(status, 201)
        status, text = self.app.handle("GET", "/notes/%d" % note["id"])
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(text)["title"], "Buy milk")

    def test_create_requires_title(self):
        status, data = self.post({"body": "no title"})
        self.assertEqual(status, 400)
        self.assertIn("title", data["error"])

    def test_title_is_stripped(self):
        _, note = self.post({"title": "  padded  "})
        self.assertEqual(note["title"], "padded")

    def test_list_returns_all_notes(self):
        self.store.add("one")
        self.store.add("two")
        status, text = self.app.handle("GET", "/notes")
        self.assertEqual(status, 200)
        self.assertEqual([n["title"] for n in json.loads(text)["notes"]], ["one", "two"])

    def test_list_filters_notes_by_tag(self):
        first = self.store.add("Plan meeting", tags=["work"])
        self.store.add("Plan trip", tags=["personal"])
        self.store.add("Review notes", tags=["workshop"])
        self.store.add("Buy milk")
        second = self.store.add("Send update", tags=["urgent", "work"])

        status, text = self.app.handle("GET", "/notes?tag=work")

        self.assertEqual(status, 200)
        self.assertEqual(json.loads(text), {"notes": [first, second]})

    def test_missing_note_is_404(self):
        status, _ = self.app.handle("GET", "/notes/99")
        self.assertEqual(status, 404)
        status, _ = self.app.handle("GET", "/notes/abc")
        self.assertEqual(status, 404)

    def test_delete_removes_note(self):
        note = self.store.add("temp")
        status, _ = self.app.handle("DELETE", "/notes/%d" % note["id"])
        self.assertEqual(status, 200)
        self.assertIsNone(self.store.get(note["id"]))


if __name__ == "__main__":
    unittest.main()
