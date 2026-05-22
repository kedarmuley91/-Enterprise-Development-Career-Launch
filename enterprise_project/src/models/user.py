from sqlalchemy import Boolean, Column, String, Enum, Float
from src.models.base import BaseModel
import enum

class UserRole(str, enum.Enum):
    USER = "user"
    TRAINER = "trainer"
    ADMIN = "admin"

class User(BaseModel):
    __tablename__ = "users"

    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    role = Column(Enum(UserRole), default=UserRole.USER, nullable=False)
    
    # Fitness specific fields
    height_cm = Column(Float, nullable=True)
    weight_kg = Column(Float, nullable=True)
    fitness_goal = Column(String(255), nullable=True) # e.g., "muscle_gain", "weight_loss"
