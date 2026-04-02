from fastapi import APIRouter

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/login")
def login():
    return {"message": "Stub login endpoint for SaaS MVP"}
