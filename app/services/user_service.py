import uuid

from typing import Optional

from app.models import User


class UserService:
    def __init__(self):
        self.users = []

    def get_user(self, user_id: str) -> Optional[User]:
        for user in self.users:
            if user.id == user_id:
                return user
        return None

    def get_users_by_ids(self, user_ids: list[str]) -> list[User]:
        return [user for user in self.users if user.id in user_ids]

    def create_user(self, full_name: str) -> User:
        user = User(id=str(uuid.uuid4()), full_name=full_name)
        self.users.append(user)
        return user
