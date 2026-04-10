from strawberry.fastapi import BaseContext

from .loaders import create_notes_loader, create_user_loader


class Context(BaseContext):
    def __init__(self, user_service, notes_service):
        self.user_service = user_service
        self.notes_service = notes_service

        self.user_loader = create_user_loader(user_service)
        self.note_loader = create_notes_loader(notes_service)
