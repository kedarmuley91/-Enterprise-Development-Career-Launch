from sqlalchemy import Column, String, Float, Integer, ForeignKey, DateTime
from sqlalchemy.sql import func
from src.models.base import BaseModel

class WorkoutSession(BaseModel):
    __tablename__ = "workout_sessions"

    user_id = Column(String(36), index=True, nullable=False)
    title = Column(String(255), nullable=False)
    duration_minutes = Column(Integer, nullable=False)
    calories_burned = Column(Float, nullable=False)
    date = Column(DateTime(timezone=True), server_default=func.now())

class AICaloriePrediction(BaseModel):
    __tablename__ = "ai_calorie_predictions"

    user_id = Column(String(36), index=True, nullable=False)
    predicted_calories_burned = Column(Float, nullable=False)
    confidence_score = Column(Float, nullable=False)
    target_date = Column(DateTime(timezone=True), nullable=False)
