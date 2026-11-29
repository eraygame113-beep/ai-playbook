class NoteStore:
    """In-memory storage for notes."""

    def __init__(self):
        self._notes = {}
        self._next_id = 1

    def add(self, title, body="", tags=None):
        note = {
            "id": self._next_id,
            "title": title,
            "body": body,
            "tags": list(tags or []),
        }
        self._notes[note["id"]] = note
        self._next_id += 1
        return note

    def get(self, note_id):
        return self._notes.get(note_id)

    def all(self):
        return list(self._notes.values())

    def delete(self, note_id):
        return self._notes.pop(note_id, None) is not None
