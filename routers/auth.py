from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class LoginRequest(BaseModel):
    username: str
    password: str

@router.get("/status")
def auth_status():
    return {"auth": "ok", "message": "Auth service is running"}

@router.post("/login")
def login(data: LoginRequest):
    if data.password == "1234":
        return {"success": True, "token": "fake-jwt-token"}
    return {"success": False, "message": "Invalid credentials"}
