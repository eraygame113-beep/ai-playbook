from notesapi.router import Router
from notesapi.store import NoteStore


def build_app(store=None):
    store = store if store is not None else NoteStore()
    app = Router()

    def list_notes(request):
        notes = store.all()
        tag_values = request.query.get("tag")
        if tag_values:
            tag = tag_values[0]
            notes = [note for note in notes if tag in note["tags"]]
        return 200, {"notes": notes}

    def create_note(request):
        title = request.body.get("title")
        if not isinstance(title, str) or not title.strip():
            return 400, {"error": "title is required"}
        tags = request.body.get("tags", [])
        if not isinstance(tags, list):
            return 400, {"error": "tags must be a list"}
        note = store.add(title.strip(), request.body.get("body", ""), tags)
        return 201, note

    def get_note(request):
        note = _find(store, request.params["id"])
        if note is None:
            return 404, {"error": "note not found"}
        return 200, note

    def delete_note(request):
        note = _find(store, request.params["id"])
        if note is None:
            return 404, {"error": "note not found"}
        store.delete(note["id"])
        return 200, {"deleted": note["id"]}

    app.add_route("GET", "/notes", list_notes)
    app.add_route("POST", "/notes", create_note)
    app.add_route("GET", "/notes/<id>", get_note)
    app.add_route("DELETE", "/notes/<id>", delete_note)
    return app


def _find(store, raw_id):
    if not raw_id.isdigit():
        return None
    return store.get(int(raw_id))
