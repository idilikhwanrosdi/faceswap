"""FaceSwap model tracking."""
from datetime import datetime
from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String, Text, JSON, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class FaceSwapModel(Base):
    """Database model for tracking trained faceswap models."""

    __tablename__ = "faceswap_models"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    description = Column(Text)

    # Model details
    model_type = Column(String)  # original, lightweight, etc.
    trainer_type = Column(String)  # Type of trainer used
    architecture = Column(String)  # Model architecture

    # Relationships
    project_id = Column(Integer, ForeignKey("projects.id"), nullable=False)

    # Paths
    model_path = Column(String, nullable=False)  # Path to model files

    # Training metadata
    training_iterations = Column(Integer, default=0)
    training_loss_a = Column(Float)
    training_loss_b = Column(Float)
    training_config = Column(JSON)

    # Status
    is_active = Column(Boolean, default=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    project = relationship("Project", back_populates="models")
