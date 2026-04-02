from fastapi import APIRouter
from schemas import TenantResponse

router = APIRouter(prefix="/api/tenants", tags=["tenants"])

@router.get("", response_model=list[TenantResponse])
def list_tenants():
    from datetime import datetime
    return [
        {"id": 1, "name": "Demo Municipality", "slug": "demo-municipality", "created_at": datetime.utcnow()},
        {"id": 2, "name": "Pilot School Network", "slug": "pilot-school-network", "created_at": datetime.utcnow()}
    ]
