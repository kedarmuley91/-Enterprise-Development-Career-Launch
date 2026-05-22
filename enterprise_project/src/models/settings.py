from sqlalchemy import Column, Boolean, String
from src.models.base import BaseModel

class SystemSetting(BaseModel):
    __tablename__ = "system_settings"

    key = Column(String(100), unique=True, index=True, nullable=False)
    value = Column(Boolean, default=False, nullable=False)
