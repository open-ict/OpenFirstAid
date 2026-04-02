from fastapi import APIRouter

router = APIRouter(prefix="/api/tenants", tags=["tenants"])

@router.get("")
def list_tenants():
    return [
        {"id": 1, "name": "Demo Municipality"},
        {"id": 2, "name": "Pilot School Network"}
    ]
