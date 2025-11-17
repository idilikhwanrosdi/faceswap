"""Job model for tracking faceswap operations."""
from datetime import datetime
from sqlalchemy import Column, DateTime, Enum, Float, ForeignKey, Integer, String, Text, JSON
from sqlalchemy.orm import relationship
import enum

from app.core.database import Base


class JobType(str, enum.Enum):
    """Job type enumeration."""
    EXTRACT = "extract"
    TRAIN = "train"
    CONVERT = "convert"


class JobStatus(str, enum.Enum):
    """Job status enumeration."""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class Job(Base):
    """Job database model for tracking faceswap operations."""

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text)

    # Job details
    job_type = Column(Enum(JobType), nullable=False)
    status = Column(Enum(JobStatus), default=JobStatus.PENDING, index=True)
    celery_task_id = Column(String, unique=True, index=True)

    # Relationships
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)

    # Configuration
    config = Column(JSON)  # Job-specific configuration

    # Progress tracking
    progress = Column(Float, default=0.0)  # 0-100
    current_step = Column(String)
    total_steps = Column(Integer)

    # Results
    result_path = Column(String)
    error_message = Column(Text)
    logs = Column(Text)

    # Timing
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="jobs")
    project = relationship("Project", back_populates="jobs")
