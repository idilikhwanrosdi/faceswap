"""Job schemas."""
from datetime import datetime
from typing import Optional, Dict, Any
from pydantic import BaseModel

from app.models.job import JobType, JobStatus


class JobBase(BaseModel):
    """Base job schema."""
    name: str
    description: Optional[str] = None
    job_type: JobType
    config: Optional[Dict[str, Any]] = None


class JobCreate(JobBase):
    """Schema for creating a job."""
    project_id: int


class JobUpdate(BaseModel):
    """Schema for updating a job."""
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[JobStatus] = None
    progress: Optional[float] = None
    current_step: Optional[str] = None


class JobInDB(JobBase):
    """Job schema as stored in database."""
    id: int
    user_id: int
    project_id: int
    status: JobStatus
    celery_task_id: Optional[str] = None
    progress: float
    current_step: Optional[str] = None
    total_steps: Optional[int] = None
    result_path: Optional[str] = None
    error_message: Optional[str] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class Job(JobInDB):
    """Job schema for API responses."""
    pass


class ExtractJobConfig(BaseModel):
    """Configuration for extract job."""
    input_dir: str
    output_dir: str
    detector: str = "s3fd"
    aligner: str = "fan"
    masker: Optional[str] = None


class TrainJobConfig(BaseModel):
    """Configuration for train job."""
    model_dir: str
    faces_a: str
    faces_b: str
    model: str = "original"
    trainer: str = "original"
    batch_size: int = 16
    iterations: int = 100000
    save_interval: int = 1000


class ConvertJobConfig(BaseModel):
    """Configuration for convert job."""
    input_dir: str
    output_dir: str
    model_dir: str
    swap_model: bool = True
    converter: str = "masked"
    mask_type: str = "extended"
