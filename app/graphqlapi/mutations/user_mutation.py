import strawberry
from strawberry.types import Info

from app.graphqlapi.types import UserType
from app.graphqlapi.inputs import CreateUserInput


@strawberry.type
class UserMutation:
    @strawberry.mutation
    def create_user(self, info: Info, data: CreateUserInput) -> UserType:
        user_service = info.context.user_service

        user = user_service.create_user(data.full_name)

        return UserType.from_model(user)
