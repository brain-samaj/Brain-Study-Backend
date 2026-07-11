from fastapi import APIRouter

router = APIRouter(
    prefix="/smart-study",
    tags=["Smart Study"],
)

@router.get("/")
def smart_study():
    return {
        "message": "AI Study Assistant Ready"
    }
