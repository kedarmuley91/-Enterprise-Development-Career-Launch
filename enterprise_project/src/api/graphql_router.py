from strawberry.fastapi import GraphQLRouter
from src.api.graphql_schema import schema

graphql_app = GraphQLRouter(schema)
