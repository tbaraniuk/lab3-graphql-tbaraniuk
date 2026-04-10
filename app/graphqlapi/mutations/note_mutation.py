import strawberry
from strawberry.types import Info

from app.graphqlapi.types import NoteType
from app.graphqlapi.inputs import CreateNoteInput


@strawberry.type
class NoteMutation:
    @strawberry.mutation
    def create_note(self, info: Info, data: CreateNoteInput) -> NoteType:
        note_service = info.context.notes_service

        note = note_service.create_note(
            user_id=data.user_id,
            content=data.content,
            tags=data.tags,
        )

        return NoteType.from_model(note)
