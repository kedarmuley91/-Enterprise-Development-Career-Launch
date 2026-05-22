from pydantic import BaseModel

class SettingUpdate(BaseModel):
    key: str
    value: bool

class SettingResponse(BaseModel):
    key: str
    value: bool
