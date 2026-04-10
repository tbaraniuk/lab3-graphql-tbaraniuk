import strawberry
from strawberry.types import Info

from .types import UserType, NoteType
from .mutations import NoteMutation, UserMutation


@strawberry.type
class Query:
    @strawberry.field
    def user(self, info: Info, user_id: str) -> UserType | None:
        user_service = info.context.user_service
        user = user_service.get_user(user_id)
        
        if not user:
            return None
            
        return UserType(id=user.id, full_name=user.full_name)

    @strawberry.field
    def notes(self, info: Info, user_id: str) -> list[NoteType]:
        notes_service = info.context.notes_service
        notes = notes_service.get_user_notes(user_id)
        return [
            NoteType(
                id=n.id,
                user_id=n.user_id,
                content=n.content,
                created_at=n.created_at,
                tags=n.tags,
            )
            for n in notes
        ]


@strawberry.type
class Mutation(UserMutation, NoteMutation):
    pass


schema = strawberry.Schema(query=Query, mutation=Mutation)
