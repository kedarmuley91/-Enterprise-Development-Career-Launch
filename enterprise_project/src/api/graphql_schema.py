import strawberry
from typing import List, Optional
from src.core.database import async_session_maker
from src.models.user import User as UserModel
from src.models.fitness import WorkoutSession as WorkoutModel
from sqlalchemy import select

@strawberry.type
class UserType:
    id: str
    email: str
    full_name: Optional[str]
    role: str

@strawberry.type
class WorkoutType:
    id: str
    user_id: str
    title: str
    duration_minutes: int
    calories_burned: float

@strawberry.type
class Query:
    @strawberry.field
    async def users(self, limit: int = 10, offset: int = 0) -> List[UserType]:
        async with async_session_maker() as session:
            result = await session.execute(select(UserModel).limit(limit).offset(offset))
            db_users = result.scalars().all()
            return [
                UserType(
                    id=str(u.id),
                    email=u.email,
                    full_name=u.full_name,
                    role=u.role.value if hasattr(u.role, 'value') else str(u.role)
                )
                for u in db_users
            ]

    @strawberry.field
    async def workouts(self, limit: int = 10, offset: int = 0) -> List[WorkoutType]:
        async with async_session_maker() as session:
            result = await session.execute(select(WorkoutModel).limit(limit).offset(offset))
            db_workouts = result.scalars().all()
            return [
                WorkoutType(
                    id=str(w.id),
                    user_id=w.user_id,
                    title=w.title,
                    duration_minutes=w.duration_minutes,
                    calories_burned=w.calories_burned
                )
                for w in db_workouts
            ]

schema = strawberry.Schema(query=Query)
