from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Device
from schemas import DeviceRegister, DeviceResponse
from deps import get_db

router = APIRouter(prefix="/api/devices", tags=["devices"])

@router.post("/register", response_model=DeviceResponse)
def register_device(payload: DeviceRegister, db: Session = Depends(get_db)):
    existing = db.query(Device).filter(Device.device_id == payload.device_id).first()
    if existing:
        return existing

    item = Device(
        tenant_id=payload.tenant_id,
        device_id=payload.device_id,
        location=payload.location,
        description=payload.description,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("", response_model=list[DeviceResponse])
def list_devices(db: Session = Depends(get_db)):
    return db.query(Device).all()
