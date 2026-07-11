from fastapi import APIRouter

router = APIRouter(
    prefix="/tests",
    tags=["Tests"],
)

@router.get("/")
def tests():
    return {
        "tests": []
    }
