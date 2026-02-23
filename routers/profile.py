from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

profile_data = {"bio": "Hello", "city": "Tashkent"}

class ProfileUpdate(BaseModel):
    bio: str
    city: str

@router.get("/")
def get_profile():
    return {"profile": profile_data}

@router.post("/")
def update_profile(data: ProfileUpdate):
    profile_data.update(data.model_dump())
    return {"updated": profile_data}
