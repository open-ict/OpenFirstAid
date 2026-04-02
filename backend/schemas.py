from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DeviceRegister(BaseModel):
    device_id: str
    location: Optional[str] = None
    description: Optional[str] = None

class DeviceResponse(BaseModel):
    id: int
    device_id: str
    location: Optional[str]
    description: Optional[str]
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class EmergencyEventCreate(BaseModel):
    device_id: str
    event_type: str = "panic_button"
    status: str
    notes: Optional[str] = None

class EmergencyEventResponse(BaseModel):
    id: int
    device_id: str
    event_type: str
    status: str
    notes: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
