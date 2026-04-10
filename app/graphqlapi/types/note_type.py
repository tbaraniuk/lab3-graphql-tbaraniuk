import strawberry
from strawberry.types import Info

from typing import List, Optional, TYPE_CHECKING, Annotated


if TYPE_CHECKING:
    from .user_type import UserType


@strawberry.type
class NoteType:
    id: str
    user_id: str
    content: str
    created_at: str
    tags: List[str]

    @strawberry.field
    async def user(
        self, info: Info
    ) -> Optional[Annotated["UserType", strawberry.lazy(".user_type")]]:
        from .user_type import UserType

        user = await info.context.user_loader.load(self.user_id)

        if user:
            return UserType.from_model(user)

        return None

    @staticmethod
    def from_model(n) -> "NoteType":
        return NoteType(
            id=n.id,
            user_id=n.user_id,
            content=n.content,
            created_at=n.created_at.isoformat(),
            tags=n.tags,
        )
