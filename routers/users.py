from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

fake_users = []

class UserCreate(BaseModel):
    name: str
    age: int

@router.get("/")
def get_users():
    return {"count": len(fake_users), "users": fake_users}

@router.post("/")
def create_user(user: UserCreate):
    new_user = {"id": len(fake_users) + 1, **user.model_dump()}
    fake_users.append(new_user)
    return {"created": new_user}
