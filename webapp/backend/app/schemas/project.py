"""Project schemas."""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ProjectBase(BaseModel):
    """Base project schema."""
    name: str
    description: Optional[str] = None


class ProjectCreate(ProjectBase):
    """Schema for creating a project."""
    pass


class ProjectUpdate(BaseModel):
    """Schema for updating a project."""
    name: Optional[str] = None
    description: Optional[str] = None


class ProjectInDB(ProjectBase):
    """Project schema as stored in database."""
    id: int
    owner_id: int
    source_dir: Optional[str] = None
    destination_dir: Optional[str] = None
    alignments_dir: Optional[str] = None
    model_dir: Optional[str] = None
    output_dir: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class Project(ProjectInDB):
    """Project schema for API responses."""
    pass
