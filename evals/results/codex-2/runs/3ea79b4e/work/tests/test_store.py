import unittest

from notesapi.store import NoteStore


class NoteStoreTests(unittest.TestCase):
    def test_ids_increase(self):
        store = NoteStore()
        self.assertEqual(store.add("a")["id"], 1)
        self.assertEqual(store.add("b")["id"], 2)

    def test_tags_are_copied(self):
        tags = ["x"]
        note = NoteStore().add("a", tags=tags)
        tags.append("y")
        self.assertEqual(note["tags"], ["x"])

    def test_delete_reports_whether_note_existed(self):
        store = NoteStore()
        note = store.add("a")
        self.assertTrue(store.delete(note["id"]))
        self.assertFalse(store.delete(note["id"]))

    def test_get_unknown_returns_none(self):
        self.assertIsNone(NoteStore().get(5))


if __name__ == "__main__":
    unittest.main()
