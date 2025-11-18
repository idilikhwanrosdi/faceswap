"""WebSocket endpoints for real-time updates."""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from sqlalchemy.orm import Session
from typing import Dict, Set
import json
import asyncio

from app.core.database import get_db
from app.models.job import Job

router = APIRouter()

# Store active WebSocket connections
active_connections: Dict[int, Set[WebSocket]] = {}


class ConnectionManager:
    """Manage WebSocket connections."""

    @staticmethod
    async def connect(job_id: int, websocket: WebSocket):
        """Connect a WebSocket to a job."""
        await websocket.accept()
        if job_id not in active_connections:
            active_connections[job_id] = set()
        active_connections[job_id].add(websocket)

    @staticmethod
    async def disconnect(job_id: int, websocket: WebSocket):
        """Disconnect a WebSocket from a job."""
        if job_id in active_connections:
            active_connections[job_id].discard(websocket)
            if not active_connections[job_id]:
                del active_connections[job_id]

    @staticmethod
    async def send_job_update(job_id: int, message: dict):
        """Send update to all connections for a job."""
        if job_id in active_connections:
            for connection in active_connections[job_id]:
                try:
                    await connection.send_json(message)
                except:
                    pass

    @staticmethod
    async def broadcast(message: dict):
        """Broadcast message to all connections."""
        for connections in active_connections.values():
            for connection in connections:
                try:
                    await connection.send_json(message)
                except:
                    pass


manager = ConnectionManager()


@router.websocket("/jobs/{job_id}")
async def websocket_job_updates(
    websocket: WebSocket,
    job_id: int,
    db: Session = Depends(get_db),
):
    """WebSocket endpoint for job progress updates."""
    await manager.connect(job_id, websocket)

    try:
        # Send initial job status
        job = db.query(Job).filter(Job.id == job_id).first()
        if job:
            await websocket.send_json({
                "type": "status",
                "job_id": job_id,
                "status": job.status.value,
                "progress": job.progress,
                "current_step": job.current_step,
            })

        # Monitor for updates from Celery
        while True:
            # Check for task updates
            if job and job.celery_task_id:
                from app.tasks.celery_app import celery_app
                task = celery_app.AsyncResult(job.celery_task_id)

                if task.state == "PROGRESS":
                    meta = task.info
                    await websocket.send_json({
                        "type": "progress",
                        "job_id": job_id,
                        "progress": meta.get("progress", 0),
                        "current_step": meta.get("current_step"),
                        "timestamp": meta.get("timestamp"),
                    })

                elif task.state in ["SUCCESS", "FAILURE"]:
                    await websocket.send_json({
                        "type": "completed",
                        "job_id": job_id,
                        "status": task.state.lower(),
                        "result": task.result if task.state == "SUCCESS" else str(task.info),
                    })
                    break

            await asyncio.sleep(1)

    except WebSocketDisconnect:
        await manager.disconnect(job_id, websocket)
    except Exception as e:
        print(f"WebSocket error: {e}")
        await manager.disconnect(job_id, websocket)
