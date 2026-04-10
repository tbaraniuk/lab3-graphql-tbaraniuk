import strawberry


@strawberry.input
class CreateNoteInput:
    user_id: str
    content: str
    tags: list[str]
