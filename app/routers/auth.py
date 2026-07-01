from fastapi import APIRouter
from app.schemas.auth import LoginRequest

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/login")
def login(login_data: LoginRequest):

    return {
        "username": login_data.username,
        "message": "Login API Working"
    }