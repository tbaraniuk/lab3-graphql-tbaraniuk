import uuid
from datetime import datetime

from typing import Optional

from app.models import Note


class NoteService:
    def __init__(self):
        self.notes = []

    def get_user_notes(self, user_id: str) -> list[Note]:
        notes = []

        for note in self.notes:
            if note.user_id == user_id:
                notes.append(note)

        return notes

    def get_notes_by_user_ids(self, user_ids: list[str]) -> list[Note]:
        notes = []

        for note in self.notes:
            if note.user_id in user_ids:
                notes.append(note)

        return notes

    def create_note(self, user_id: str, content: str, tags: list[str]) -> Note:
        note = Note(
            id=str(uuid.uuid4()),
            user_id=user_id,
            content=content,
            tags=tags,
            created_at=datetime.now(),
        )
        self.notes.append(note)
        return note
