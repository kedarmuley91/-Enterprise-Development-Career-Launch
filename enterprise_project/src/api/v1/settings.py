from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.api import deps
from src.models.user import User
from src.models.settings import SystemSetting
from src.models.settings_schema import SettingUpdate, SettingResponse
from typing import Dict

router = APIRouter()

DEFAULT_SETTINGS = {
    "twoFactor": True,
    "apiRotation": False,
    "ipWhitelist": False,
    "autoRenew": True,
    "emailInvoices": False,
    "overageAlerts": False,
    "emailAlerts": True,
    "smsAlerts": False,
    "slackWebhooks": False,
}

@router.get("/", response_model=Dict[str, bool])
async def get_settings(
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    result = await db.execute(select(SystemSetting))
    db_settings = result.scalars().all()
    
    settings_dict = {setting.key: setting.value for setting in db_settings}
    
    full_settings = {**DEFAULT_SETTINGS, **settings_dict}
    return full_settings

@router.post("/", response_model=SettingResponse)
async def update_setting(
    setting_in: SettingUpdate,
    db: AsyncSession = Depends(deps.get_db),
    current_user: User = Depends(deps.get_current_user)
):
    result = await db.execute(select(SystemSetting).where(SystemSetting.key == setting_in.key))
    db_setting = result.scalars().first()
    
    if db_setting:
        db_setting.value = setting_in.value
    else:
        db_setting = SystemSetting(key=setting_in.key, value=setting_in.value)
        db.add(db_setting)
        
    await db.commit()
    await db.refresh(db_setting)
    return db_setting
