from fastapi import FastAPI

from app.routers.classroom import router as classroom_router
from app.routers.division import router as division_router
from app.routers.user import router as user_router
from app.routers.user_type import router as user_type_router

from app.auth.auth_router import router as auth_router

app = FastAPI(
    title="Student Management System"
)

app.include_router(classroom_router)
app.include_router(division_router)
app.include_router(user_router)
app.include_router(user_type_router)

app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "Student Management System API"
    }