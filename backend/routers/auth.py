from fastapi import APIRouter
from schemas import UserLogin, TokenResponse
from security import create_access_token

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
def login(payload: UserLogin):
    # MVP stub: replace with DB-backed credential verification in next iteration
    if payload.email and payload.password:
        return TokenResponse(access_token=create_access_token(payload.email))
    return TokenResponse(access_token="")
