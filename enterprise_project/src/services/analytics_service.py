from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from src.models.user import User
from src.models.fitness import WorkoutSession
from typing import Dict, Any

class AnalyticsService:
    @staticmethod
    async def get_dashboard_metrics(db: AsyncSession) -> Dict[str, Any]:
        """
        Aggregates key metrics for the enterprise dashboard.
        """
        # Count total users
        total_users_result = await db.execute(select(func.count(User.id)))
        total_users = total_users_result.scalar_one()

        # Count total workouts
        total_workouts_result = await db.execute(select(func.count(WorkoutSession.id)))
        total_workouts = total_workouts_result.scalar_one()

        # Dummy fitness analytics stats
        return {
            "total_users": total_users,
            "total_workouts": total_workouts,
            "total_calories_burned": 245300.0, # Stub value
            "workouts_today": 12 # Stub value
        }

analytics_service = AnalyticsService()
