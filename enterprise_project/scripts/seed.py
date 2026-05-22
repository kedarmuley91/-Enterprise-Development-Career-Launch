import asyncio
from sqlalchemy import select
from src.core.database import async_session_maker, engine
from src.models.base import Base
from src.models.user import User, UserRole
from src.models.settings import SystemSetting
from src.models.fitness import WorkoutSession
from src.core.security import get_password_hash

async def seed_db():
    print("Initializing database tables...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        
    async with async_session_maker() as session:
        # Check if users already exist
        result = await session.execute(select(User))
        existing_users = result.scalars().all()
        
        if not existing_users:
            print("Seeding users...")
            admin_user = User(
                email="admin@aurafit.ai",
                hashed_password=get_password_hash("adminpassword123"),
                full_name="Enterprise Administrator",
                role=UserRole.ADMIN,
                is_active=True,
                is_verified=True
            )
            trainer_user = User(
                email="trainer@aurafit.ai",
                hashed_password=get_password_hash("trainerpassword123"),
                full_name="Lead Fitness Trainer",
                role=UserRole.TRAINER,
                is_active=True,
                is_verified=True
            )
            regular_user = User(
                email="user@aurafit.ai",
                hashed_password=get_password_hash("userpassword123"),
                full_name="Sarah Connor",
                role=UserRole.USER,
                is_active=True,
                is_verified=True,
                height_cm=165.5,
                weight_kg=58.2,
                fitness_goal="weight_loss"
            )
            session.add_all([admin_user, trainer_user, regular_user])
            await session.commit()
            print("Users seeded successfully.")
        else:
            print("Users table already populated.")
            
        # Seed system settings
        result = await session.execute(select(SystemSetting))
        existing_settings = result.scalars().all()
        
        if not existing_settings:
            print("Seeding platform settings...")
            settings_to_seed = [
                SystemSetting(key="twoFactor", value=True),
                SystemSetting(key="apiRotation", value=False),
                SystemSetting(key="ipWhitelist", value=False),
                SystemSetting(key="autoRenew", value=True),
                SystemSetting(key="emailInvoices", value=False),
                SystemSetting(key="overageAlerts", value=False),
                SystemSetting(key="emailAlerts", value=True),
                SystemSetting(key="smsAlerts", value=False),
                SystemSetting(key="slackWebhooks", value=False),
            ]
            session.add_all(settings_to_seed)
            await session.commit()
            print("Platform settings seeded successfully.")
        else:
            print("Platform settings already populated.")
            
        # Seed workout sessions for the metrics dashboard
        result = await session.execute(select(WorkoutSession))
        existing_workouts = result.scalars().all()
        
        if not existing_workouts:
            print("Seeding workout sessions...")
            # We fetch a user id to link the workouts
            user_result = await session.execute(select(User).where(User.role == UserRole.USER))
            usr = user_result.scalars().first()
            user_id = usr.id if usr else "dummy_user_id"
            
            workouts = [
                WorkoutSession(user_id=user_id, title="Morning HIIT Cardio", duration_minutes=30, calories_burned=350.0),
                WorkoutSession(user_id=user_id, title="Strength: Push Day", duration_minutes=45, calories_burned=420.0),
                WorkoutSession(user_id=user_id, title="Strength: Pull Day", duration_minutes=50, calories_burned=480.0),
                WorkoutSession(user_id=user_id, title="Power Yoga Stretch", duration_minutes=25, calories_burned=150.0),
                WorkoutSession(user_id=user_id, title="Evening Jogging", duration_minutes=40, calories_burned=500.0)
            ]
            session.add_all(workouts)
            await session.commit()
            print("Workout sessions seeded successfully.")
        else:
            print("Workout sessions already populated.")
            
    print("Database seeding completed.")

if __name__ == "__main__":
    asyncio.run(seed_db())
