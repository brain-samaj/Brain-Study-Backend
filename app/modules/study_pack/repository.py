from sqlalchemy.orm import Session

from app.modules.study_pack.models import StudyPack


class StudyPackRepository:

    def create(
        self,
        db: Session,
        *,
        user_id: str,
        title: str,
        original_filename: str,
        summary: str,
        study_guide: str,
        flashcards: str,
        quiz: str,
    ) -> StudyPack:

        study_pack = StudyPack(
            user_id=user_id,
            title=title,
            original_filename=original_filename,
            summary=summary,
            study_guide=study_guide,
            flashcards=flashcards,
            quiz=quiz,
        )

        db.add(study_pack)
        db.commit()
        db.refresh(study_pack)

        return study_pack

    def get(self, db: Session, study_pack_id: str):

        return (
            db.query(StudyPack)
            .filter(StudyPack.id == study_pack_id)
            .first()
        )

    def get_all(self, db: Session, user_id: str):

        return (
            db.query(StudyPack)
            .filter(StudyPack.user_id == user_id)
            .order_by(StudyPack.created_at.desc())
            .all()
        )

    def delete(self, db: Session, study_pack_id: str):

        study_pack = self.get(db, study_pack_id)

        if study_pack:
            db.delete(study_pack)
            db.commit()

        return study_pack


study_pack_repository = StudyPackRepository()
