"""File upload endpoints (stored locally in the uploads folder)."""
from __future__ import annotations

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

from app.core.config import settings
from app.utils.files import save_upload

router = APIRouter(prefix="/files", tags=["files"])


@router.post("/upload", status_code=201)
async def upload_file(file: UploadFile = File(...)) -> dict[str, str]:
    """Upload a single file to the local uploads directory."""
    dest = save_upload(file)
    return {
        "filename": dest.name,
        "original_name": file.filename or "",
        "path": str(dest),
    }


@router.get("/{filename}")
def download_file(filename: str) -> FileResponse:
    """Download a previously uploaded file."""
    path = settings.upload_dir / filename
    if not path.exists() or not path.is_file():
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(path)
