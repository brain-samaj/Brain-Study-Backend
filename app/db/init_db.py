from app.core.database import engine
from app.db.base import Base

# Users
from app.modules.users.models import User

# Uploads
from app.modules.uploads.models import Upload

# Study Packs
from app.modules.study_pack.models import StudyPack

# Flashcards
from app.modules.flashcards.models import Flashcard

# Assessments
from app.modules.assessment.models import Assessment

# Progress
from app.modules.progress.models import Progress

# Study Planner
from app.modules.study_planner.models import StudyPlanner


def init_db():
    Base.metadata.create_all(bind=engine)
