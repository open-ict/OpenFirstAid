from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Device, EmergencyEvent
from schemas import EmergencyEventCreate, EmergencyEventResponse
from deps import get_db

router = APIRouter(prefix="/api/events", tags=["events"])

@router.post("", response_model=EmergencyEventResponse)
def create_event(payload: EmergencyEventCreate, db: Session = Depends(get_db)):
    device = db.query(Device).filter(Device.device_id == payload.device_id).first()
    if not device:
        raise HTTPException(status_code=404, detail="Device not registered")

    event = EmergencyEvent(
        tenant_id=payload.tenant_id,
        device_id=payload.device_id,
        event_type=payload.event_type,
        status=payload.status,
        notes=payload.notes,
    )
    db.add(event)
    db.commit()
    db.refresh(event)
    return event

@router.get("", response_model=list[EmergencyEventResponse])
def list_events(db: Session = Depends(get_db)):
    return db.query(EmergencyEvent).order_by(EmergencyEvent.created_at.desc()).all()
