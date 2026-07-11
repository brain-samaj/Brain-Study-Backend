from fastapi import APIRouter

from app.modules.auth.router import router as auth_router
from app.modules.uploads.router import router as upload_router
from app.modules.study_pack.router import router as study_pack_router
from app.modules.study_pack.topic_router import router as topic_router
from app.modules.flashcards.router import router as flashcard_router
from app.modules.assessment.router import router as assessment_router
from app.modules.progress.router import router as progress_router
from app.modules.dashboard.router import router as dashboard_router
from app.modules.study_planner.router import router as study_planner_router
from app.modules.study_guide.router import router as study_guide_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(upload_router)
api_router.include_router(study_pack_router)
api_router.include_router(topic_router)
api_router.include_router(flashcard_router)
api_router.include_router(assessment_router)
api_router.include_router(progress_router)
api_router.include_router(dashboard_router)
api_router.include_router(study_planner_router)
api_router.include_router(study_guide_router)
