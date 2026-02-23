from fastapi import FastAPI
from routers import users, auth, profile

app = FastAPI(title="Project Users")

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(profile.router, prefix="/profile", tags=["Profile"])
