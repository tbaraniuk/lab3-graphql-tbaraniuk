import strawberry
from strawberry.types import Info

from typing import List, Annotated, TYPE_CHECKING


if TYPE_CHECKING:
    from .note_type import NoteType


@strawberry.type
class UserType:
    id: str
    full_name: str

    @strawberry.field
    async def notes(
        self, info: Info
    ) -> List[Annotated["NoteType", strawberry.lazy(".note_type")]]:
        from .note_type import NoteType

        notes = await info.context.note_loader.load(self.id)
        return [NoteType.from_model(n) for n in notes]

    @staticmethod
    def from_model(user) -> "UserType":
        return UserType(id=user.id, full_name=user.full_name)
