"""Project model."""
from datetime import datetime
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from app.core.database import Base


class Project(Base):
    """Project database model for organizing faceswap work."""

    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Paths
    source_dir = Column(String)  # Directory for source images/videos
    destination_dir = Column(String)  # Directory for destination images/videos
    alignments_dir = Column(String)  # Directory for alignment files
    model_dir = Column(String)  # Directory for trained models
    output_dir = Column(String)  # Directory for output files

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    owner = relationship("User", back_populates="projects")
    jobs = relationship("Job", back_populates="project", cascade="all, delete-orphan")
    models = relationship("FaceSwapModel", back_populates="project", cascade="all, delete-orphan")
