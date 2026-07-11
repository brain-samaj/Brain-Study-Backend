from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.auth import get_current_user

from app.modules.users.models import User
from app.modules.uploads import service, schemas

router = APIRouter(prefix="/uploads", tags=["Uploads"])


@router.post("", response_model=schemas.UploadResponse)
def upload_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.save_upload(db, file, user)


@router.get("", response_model=list[schemas.UploadResponse])
def list_uploads(
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.get_user_uploads(db, user)


@router.delete("/{upload_id}")
def delete_file(
    upload_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    return service.delete_upload(db, upload_id, user)
