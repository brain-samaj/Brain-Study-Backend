from datetime import datetime
from pydantic import BaseModel


class UploadResponse(BaseModel):
    id: int
    original_filename: str
    mime_type: str
    file_size: int
    created_at: datetime

    class Config:
        from_attributes = True
