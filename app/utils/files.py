"""Helpers for safe file uploads."""
from __future__ import annotations

import uuid
from pathlib import Path

from fastapi import HTTPException, UploadFile

from app.core.config import settings


def validate_upload(file: UploadFile) -> None:
    """Validate size and extension of an uploaded file."""
    ext = Path(file.filename or "").suffix.lower()
    if ext not in settings.allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail=f"File type '{ext}' not allowed. Allowed: "
            f"{', '.join(sorted(settings.allowed_extensions))}",
        )


def save_upload(file: UploadFile) -> Path:
    """Persist an uploaded file with a unique name; return its path."""
    validate_upload(file)
    ext = Path(file.filename or "").suffix.lower()
    unique_name = f"{uuid.uuid4().hex}{ext}"
    dest = settings.upload_dir / unique_name

    with dest.open("wb") as buffer:
        # Stream in chunks to avoid loading large files into memory.
        for chunk in iter(lambda: file.file.read(1024 * 1024), b""):
            buffer.write(chunk)

    return dest
