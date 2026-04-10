from strawberry.dataloader import DataLoader

from app.models import User


class UserLoader:
    def __init__(self, user_service):
        self.user_service = user_service

    async def batch_load_by_user_ids(self, user_ids: list[str]):
        users = self.user_service.get_users_by_ids(user_ids)

        users_map: dict[str, User] = {user.id: user for user in users}

        return [users_map.get(uid, None) for uid in user_ids]


def create_user_loader(user_service) -> DataLoader:
    loader = UserLoader(user_service)
    return DataLoader(load_fn=loader.batch_load_by_user_ids)
