from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from app.graphqlapi import schema, Context
from app.services import NoteService, UserService


user_service = UserService()
notes_service = NoteService()


async def get_context() -> Context:
    return Context(user_service=user_service, notes_service=notes_service)


graphql_app = GraphQLRouter(schema=schema, context_getter=get_context)  # type: ignore[arg-type]

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")
