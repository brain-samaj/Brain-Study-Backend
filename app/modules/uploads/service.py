import os
import uuid
from typing import List

from docx import Document
from fastapi import HTTPException, UploadFile
from pypdf import PdfReader
from pptx import Presentation
from sqlalchemy.orm import Session

from app.modules.uploads.models import Upload
from app.modules.users.models import User

UPLOAD_DIR = "app/uploads"

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".pptx",
    ".txt",
}

MAX_FILE_SIZE = 10 * 1024 * 1024

os.makedirs(UPLOAD_DIR, exist_ok=True)


def _validate_file(file: UploadFile):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename.",
        )

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {extension}",
        )


def extract_pdf(path: str) -> str:
    reader = PdfReader(path)

    text = []

    for page in reader.pages:
        try:
            page_text = page.extract_text()

            if page_text:
                text.append(page_text)

        except Exception:
            continue

    return "\n".join(text)


def extract_docx(path: str) -> str:
    document = Document(path)

    paragraphs = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            paragraphs.append(paragraph.text)

    return "\n".join(paragraphs)


def extract_pptx(path: str) -> str:
    presentation = Presentation(path)

    slides = []

    for slide in presentation.slides:

        for shape in slide.shapes:

            if hasattr(shape, "text"):

                value = shape.text.strip()

                if value:
                    slides.append(value)

    return "\n".join(slides)


def extract_txt(path: str) -> str:
    with open(
        path,
        "r",
        encoding="utf-8",
        errors="ignore",
    ) as file:
        return file.read()


def extract_text(file_path: str) -> str:

    extension = os.path.splitext(file_path)[1].lower()

    try:

        if extension == ".pdf":
            return extract_pdf(file_path)

        if extension == ".docx":
            return extract_docx(file_path)

        if extension == ".pptx":
            return extract_pptx(file_path)

        if extension == ".txt":
            return extract_txt(file_path)

        return ""

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Unable to extract text: {str(e)}",
        )


def save_upload(
    db: Session,
    file: UploadFile,
    user: User,
):
    _validate_file(file)

    content = file.file.read()

    size = len(content)

    if size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail="File too large (10MB max).",
        )

    stored_filename = (
        f"{uuid.uuid4().hex}_{file.filename}"
    )

    file_path = os.path.join(
        UPLOAD_DIR,
        stored_filename,
    )

    with open(file_path, "wb") as destination:
        destination.write(content)

    extracted_text = extract_text(file_path)

    upload = Upload(
        user_id=user.id,
        original_filename=file.filename,
        stored_filename=stored_filename,
        file_path=file_path,
        mime_type=file.content_type
        or "application/octet-stream",
        file_size=size,
        text_content=extracted_text,
    )

    db.add(upload)
    db.commit()
    db.refresh(upload)

    return upload


def get_user_uploads(
    db: Session,
    user: User,
) -> List[Upload]:

    return (
        db.query(Upload)
        .filter(
            Upload.user_id == user.id
        )
        .order_by(
            Upload.created_at.desc()
        )
        .all()
    )


def get_upload_by_id(
    db: Session,
    upload_id: int,
    user: User,
) -> Upload:

    upload = (
        db.query(Upload)
        .filter(
            Upload.id == upload_id,
            Upload.user_id == user.id,
        )
        .first()
    )

    if upload is None:
        raise HTTPException(
            status_code=404,
            detail="Upload not found.",
        )

    return upload


def delete_upload(
    db: Session,
    upload_id: int,
    user: User,
):

    upload = get_upload_by_id(
        db,
        upload_id,
        user,
    )

    if os.path.exists(upload.file_path):

        try:
            os.remove(upload.file_path)

        except Exception:
            pass

    db.delete(upload)

    db.commit()

    return {
        "message": "Upload deleted successfully."
    }


def get_text_content(
    db: Session,
    upload_id: int,
    user: User,
) -> str:

    upload = get_upload_by_id(
        db,
        upload_id,
        user,
    )

    return upload.text_content


def update_text_content(
    db: Session,
    upload_id: int,
    text: str,
    user: User,
):

    upload = get_upload_by_id(
        db,
        upload_id,
        user,
    )

    upload.text_content = text

    db.commit()

    db.refresh(upload)

    return upload


def clean_text(text: str) -> str:
    """
    Clean extracted text before AI processing.
    """

    if not text:
        return ""

    lines = []

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        lines.append(line)

    return "\n".join(lines)


def prepare_for_ai(
    db: Session,
    upload_id: int,
    user: User,
):

    upload = get_upload_by_id(
        db,
        upload_id,
        user,
    )

    cleaned_text = clean_text(
        upload.text_content
    )

    upload.text_content = cleaned_text

    db.commit()

    db.refresh(upload)

    return {
        "upload_id": upload.id,
        "filename": upload.original_filename,
        "characters": len(cleaned_text),
        "words": len(cleaned_text.split()),
        "status": "ready_for_ai",
    }


def upload_statistics(
    db: Session,
    user: User,
):

    uploads = get_user_uploads(
        db,
        user,
    )

    total_files = len(uploads)

    total_size = sum(
        upload.file_size
        for upload in uploads
    )

    total_words = sum(
        len(upload.text_content.split())
        for upload in uploads
    )

    return {
        "total_files": total_files,
        "total_storage_bytes": total_size,
        "total_words": total_words,
    }


def search_uploads(
    db: Session,
    keyword: str,
    user: User,
):

    keyword = keyword.lower()

    uploads = get_user_uploads(
        db,
        user,
    )

    results = []

    for upload in uploads:

        if (
            keyword in upload.original_filename.lower()
            or keyword in upload.text_content.lower()
        ):
            results.append(upload)

    return results

