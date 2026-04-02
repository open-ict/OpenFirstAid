from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class TenantResponse(BaseModel):
    id: int
    name: str
    slug: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class DeviceRegister(BaseModel):
    tenant_id: Optional[int] = None
    device_id: str
    location: Optional[str] = None
    description: Optional[str] = None

class DeviceResponse(BaseModel):
    id: int
    tenant_id: Optional[int]
    device_id: str
    location: Optional[str]
    description: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class EmergencyEventCreate(BaseModel):
    tenant_id: Optional[int] = None
    device_id: str
    event_type: str = "panic_button"
    status: str
    notes: Optional[str] = None

class EmergencyEventResponse(BaseModel):
    id: int
    tenant_id: Optional[int]
    device_id: str
    event_type: str
    status: str
    notes: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
