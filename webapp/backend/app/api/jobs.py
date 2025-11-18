"""Job management endpoints."""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from datetime import datetime

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.user import User
from app.models.job import Job, JobStatus, JobType
from app.models.project import Project
from app.schemas.job import (
    Job as JobSchema,
    JobCreate,
    JobUpdate,
    ExtractJobConfig,
    TrainJobConfig,
    ConvertJobConfig,
)
from app.tasks.faceswap_tasks import extract_faces, train_model, convert_faces

router = APIRouter()


@router.get("/", response_model=List[JobSchema])
def list_jobs(
    skip: int = 0,
    limit: int = 100,
    project_id: int = None,
    status_filter: JobStatus = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """List all jobs for current user."""
    query = db.query(Job).filter(Job.user_id == current_user.id)

    if project_id:
        query = query.filter(Job.project_id == project_id)

    if status_filter:
        query = query.filter(Job.status == status_filter)

    jobs = query.order_by(Job.created_at.desc()).offset(skip).limit(limit).all()
    return jobs


@router.post("/extract", response_model=JobSchema)
def create_extract_job(
    job_in: JobCreate,
    config: ExtractJobConfig,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a face extraction job."""
    # Verify project access
    project = db.query(Project).filter(Project.id == job_in.project_id).first()
    if not project or project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    # Create job
    job = Job(
        name=job_in.name,
        description=job_in.description,
        job_type=JobType.EXTRACT,
        user_id=current_user.id,
        project_id=job_in.project_id,
        config=config.dict(),
        status=JobStatus.PENDING,
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    # Start Celery task
    task = extract_faces.apply_async(args=[job.id, config.dict()])
    job.celery_task_id = task.id
    job.status = JobStatus.RUNNING
    job.started_at = datetime.utcnow()
    db.commit()

    return job


@router.post("/train", response_model=JobSchema)
def create_train_job(
    job_in: JobCreate,
    config: TrainJobConfig,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a model training job."""
    # Verify project access
    project = db.query(Project).filter(Project.id == job_in.project_id).first()
    if not project or project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    # Create job
    job = Job(
        name=job_in.name,
        description=job_in.description,
        job_type=JobType.TRAIN,
        user_id=current_user.id,
        project_id=job_in.project_id,
        config=config.dict(),
        status=JobStatus.PENDING,
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    # Start Celery task
    task = train_model.apply_async(args=[job.id, config.dict()])
    job.celery_task_id = task.id
    job.status = JobStatus.RUNNING
    job.started_at = datetime.utcnow()
    db.commit()

    return job


@router.post("/convert", response_model=JobSchema)
def create_convert_job(
    job_in: JobCreate,
    config: ConvertJobConfig,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Create a face conversion job."""
    # Verify project access
    project = db.query(Project).filter(Project.id == job_in.project_id).first()
    if not project or project.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )

    # Create job
    job = Job(
        name=job_in.name,
        description=job_in.description,
        job_type=JobType.CONVERT,
        user_id=current_user.id,
        project_id=job_in.project_id,
        config=config.dict(),
        status=JobStatus.PENDING,
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    # Start Celery task
    task = convert_faces.apply_async(args=[job.id, config.dict()])
    job.celery_task_id = task.id
    job.status = JobStatus.RUNNING
    job.started_at = datetime.utcnow()
    db.commit()

    return job


@router.get("/{job_id}", response_model=JobSchema)
def get_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get job by ID."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    if job.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough privileges",
        )

    return job


@router.post("/{job_id}/cancel")
def cancel_job(
    job_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Cancel a running job."""
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found",
        )

    if job.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough privileges",
        )

    if job.status not in [JobStatus.PENDING, JobStatus.RUNNING]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Job cannot be cancelled",
        )

    # Cancel Celery task
    if job.celery_task_id:
        from app.tasks.celery_app import celery_app
        celery_app.control.revoke(job.celery_task_id, terminate=True)

    job.status = JobStatus.CANCELLED
    job.completed_at = datetime.utcnow()
    db.commit()

    return {"status": "success", "message": "Job cancelled"}
