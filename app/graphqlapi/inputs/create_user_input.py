import strawberry


@strawberry.input
class CreateUserInput:
    full_name: str
