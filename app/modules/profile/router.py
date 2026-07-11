from fastapi import APIRouter

router = APIRouter(
    prefix="/profile",
    tags=["Profile"],
)

@router.get("/")
def profile():
    return {
        "name": "Student",
        "email": "student@example.com",
        "role": "student"
    }
