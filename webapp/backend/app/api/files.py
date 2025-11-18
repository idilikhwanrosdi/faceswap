"""File upload and management endpoints."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from pathlib import Path
import shutil
import aiofiles
import os

from app.core.database import get_db
from app.core.config import settings
from app.api.deps import get_current_user
from app.models.user import User
from app.models.project import Project

router = APIRouter()


@router.post("/upload/{project_id}/{folder}")
async def upload_files(
    project_id: int,
    folder: str,  # source, destination, etc.
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Upload files to a project folder."""
    # Verify project access
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project or project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    # Determine target directory
    folder_map = {
        "source": project.source_dir,
        "destination": project.destination_dir,
        "alignments": project.alignments_dir,
    }

    if folder not in folder_map:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid folder",
        )

    target_dir = Path(folder_map[folder])
    uploaded_files = []

    for file in files:
        # Check file size
        file_path = target_dir / file.filename

        try:
            # Save file
            async with aiofiles.open(file_path, "wb") as f:
                content = await file.read()
                if len(content) > settings.MAX_UPLOAD_SIZE:
                    raise HTTPException(
                        status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                        detail=f"File {file.filename} is too large",
                    )
                await f.write(content)

            uploaded_files.append({
                "filename": file.filename,
                "path": str(file_path),
                "size": len(content),
            })

        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Failed to upload {file.filename}: {str(e)}",
            )

    return {
        "status": "success",
        "uploaded": len(uploaded_files),
        "files": uploaded_files,
    }


@router.get("/list/{project_id}/{folder}")
def list_files(
    project_id: int,
    folder: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """List files in a project folder."""
    # Verify project access
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project or project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    folder_map = {
        "source": project.source_dir,
        "destination": project.destination_dir,
        "alignments": project.alignments_dir,
        "models": project.model_dir,
        "output": project.output_dir,
    }

    if folder not in folder_map:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid folder",
        )

    target_dir = Path(folder_map[folder])
    if not target_dir.exists():
        return {"files": []}

    files = []
    for item in target_dir.iterdir():
        if item.is_file():
            files.append({
                "name": item.name,
                "path": str(item),
                "size": item.stat().st_size,
                "modified": item.stat().st_mtime,
            })

    return {"files": files}


@router.delete("/delete/{project_id}/{folder}/{filename}")
def delete_file(
    project_id: int,
    folder: str,
    filename: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Delete a file from a project folder."""
    # Verify project access
    project = db.query(Project).filter(Project.id == project_id).first()
    if not project or project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    folder_map = {
        "source": project.source_dir,
        "destination": project.destination_dir,
        "alignments": project.alignments_dir,
        "models": project.model_dir,
        "output": project.output_dir,
    }

    if folder not in folder_map:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid folder",
        )

    file_path = Path(folder_map[folder]) / filename
    if not file_path.exists():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="File not found",
        )

    # Security check: ensure file is within project directory
    if not str(file_path.resolve()).startswith(str(Path(folder_map[folder]).resolve())):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied",
        )

    file_path.unlink()

    return {"status": "success", "message": "File deleted"}
