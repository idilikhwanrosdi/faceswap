# FaceSwap Enterprise API Documentation

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication

All protected endpoints require JWT token in the Authorization header:
```
Authorization: Bearer <access_token>
```

### Register User
```http
POST /auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "password": "password",
  "full_name": "Full Name" // optional
}

Response: 200 OK
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "full_name": "Full Name",
  "is_active": true,
  "is_superuser": false,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

### Login
```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=username&password=password

Response: 200 OK
{
  "access_token": "eyJ...",
  "refresh_token": "eyJ...",
  "token_type": "bearer"
}
```

## Projects

### List Projects
```http
GET /projects?skip=0&limit=100
Authorization: Bearer <token>

Response: 200 OK
[
  {
    "id": 1,
    "name": "My Project",
    "description": "Project description",
    "owner_id": 1,
    "source_dir": "/data/uploads/1/my-project/source",
    "destination_dir": "/data/uploads/1/my-project/destination",
    "alignments_dir": "/data/uploads/1/my-project/alignments",
    "model_dir": "/data/uploads/1/my-project/models",
    "output_dir": "/data/uploads/1/my-project/output",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

### Create Project
```http
POST /projects
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "My Project",
  "description": "Project description"
}

Response: 200 OK
{
  "id": 1,
  "name": "My Project",
  "description": "Project description",
  // ... other fields
}
```

### Get Project
```http
GET /projects/{id}
Authorization: Bearer <token>

Response: 200 OK
{
  "id": 1,
  "name": "My Project",
  // ... other fields
}
```

### Update Project
```http
PUT /projects/{id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Updated Name",
  "description": "Updated description"
}

Response: 200 OK
{
  "id": 1,
  "name": "Updated Name",
  // ... other fields
}
```

### Delete Project
```http
DELETE /projects/{id}
Authorization: Bearer <token>

Response: 200 OK
{
  "status": "success",
  "message": "Project deleted"
}
```

## Jobs

### List Jobs
```http
GET /jobs?skip=0&limit=100&project_id=1&status_filter=running
Authorization: Bearer <token>

Response: 200 OK
[
  {
    "id": 1,
    "name": "Extract Faces",
    "description": "Extract faces from video",
    "job_type": "extract",
    "status": "running",
    "celery_task_id": "abc-123",
    "user_id": 1,
    "project_id": 1,
    "config": { ... },
    "progress": 45.5,
    "current_step": "Processing frame 100",
    "total_steps": null,
    "result_path": null,
    "error_message": null,
    "started_at": "2024-01-01T00:00:00",
    "completed_at": null,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

### Create Extract Job
```http
POST /jobs/extract
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Extract Faces",
  "description": "Extract from video",
  "project_id": 1,
  "job_type": "extract",
  "config": {
    "input_dir": "/data/uploads/1/project/source",
    "output_dir": "/data/uploads/1/project/alignments",
    "detector": "s3fd",
    "aligner": "fan",
    "masker": null
  }
}

Response: 200 OK
{
  "id": 1,
  "name": "Extract Faces",
  "status": "running",
  // ... other fields
}
```

### Create Train Job
```http
POST /jobs/train
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Train Model",
  "description": "Train face swap model",
  "project_id": 1,
  "job_type": "train",
  "config": {
    "model_dir": "/data/uploads/1/project/models",
    "faces_a": "/data/uploads/1/project/alignments/person_a",
    "faces_b": "/data/uploads/1/project/alignments/person_b",
    "model": "original",
    "trainer": "original",
    "batch_size": 16,
    "iterations": 100000,
    "save_interval": 1000
  }
}

Response: 200 OK
{
  "id": 2,
  "name": "Train Model",
  "status": "running",
  // ... other fields
}
```

### Create Convert Job
```http
POST /jobs/convert
Authorization: Bearer <token>
Content-Type: application/json

{
  "name": "Convert Video",
  "description": "Apply face swap",
  "project_id": 1,
  "job_type": "convert",
  "config": {
    "input_dir": "/data/uploads/1/project/source",
    "output_dir": "/data/uploads/1/project/output",
    "model_dir": "/data/uploads/1/project/models",
    "swap_model": true,
    "converter": "masked",
    "mask_type": "extended"
  }
}

Response: 200 OK
{
  "id": 3,
  "name": "Convert Video",
  "status": "running",
  // ... other fields
}
```

### Get Job
```http
GET /jobs/{id}
Authorization: Bearer <token>

Response: 200 OK
{
  "id": 1,
  "name": "Extract Faces",
  "status": "completed",
  "progress": 100,
  // ... other fields
}
```

### Cancel Job
```http
POST /jobs/{id}/cancel
Authorization: Bearer <token>

Response: 200 OK
{
  "status": "success",
  "message": "Job cancelled"
}
```

## Files

### Upload Files
```http
POST /files/upload/{project_id}/{folder}
Authorization: Bearer <token>
Content-Type: multipart/form-data

files: [file1, file2, ...]

// folder can be: source, destination, alignments

Response: 200 OK
{
  "status": "success",
  "uploaded": 2,
  "files": [
    {
      "filename": "video.mp4",
      "path": "/data/uploads/1/project/source/video.mp4",
      "size": 1024000
    }
  ]
}
```

### List Files
```http
GET /files/list/{project_id}/{folder}
Authorization: Bearer <token>

// folder can be: source, destination, alignments, models, output

Response: 200 OK
{
  "files": [
    {
      "name": "video.mp4",
      "path": "/data/uploads/1/project/source/video.mp4",
      "size": 1024000,
      "modified": 1640000000
    }
  ]
}
```

### Delete File
```http
DELETE /files/delete/{project_id}/{folder}/{filename}
Authorization: Bearer <token>

Response: 200 OK
{
  "status": "success",
  "message": "File deleted"
}
```

## WebSocket

### Job Progress Updates
```
WS /ws/jobs/{job_id}

// Connect to WebSocket for real-time updates

// Message types:
{
  "type": "status",
  "job_id": 1,
  "status": "running",
  "progress": 0,
  "current_step": null
}

{
  "type": "progress",
  "job_id": 1,
  "progress": 45.5,
  "current_step": "Processing frame 100",
  "timestamp": "2024-01-01T00:00:00"
}

{
  "type": "completed",
  "job_id": 1,
  "status": "success",
  "result": {
    "status": "success",
    "output_dir": "/data/uploads/1/project/output"
  }
}
```

## Error Responses

### 400 Bad Request
```json
{
  "detail": "Invalid input data"
}
```

### 401 Unauthorized
```json
{
  "detail": "Could not validate credentials"
}
```

### 403 Forbidden
```json
{
  "detail": "Not enough privileges"
}
```

### 404 Not Found
```json
{
  "detail": "Resource not found"
}
```

### 422 Unprocessable Entity
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "Invalid email format",
      "type": "value_error"
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

## Rate Limiting

Currently no rate limiting is implemented. In production, consider:
- Implementing rate limiting per user
- Queue limits for concurrent jobs
- File upload size limits (currently 5GB)

## Pagination

List endpoints support pagination:
- `skip`: Number of items to skip (default: 0)
- `limit`: Maximum items to return (default: 100)

## Job Status Flow

```
PENDING -> RUNNING -> COMPLETED
                  \-> FAILED
                  \-> CANCELLED
```

## Best Practices

1. **Authentication**: Store tokens securely, refresh before expiration
2. **File Uploads**: Use multipart/form-data for large files
3. **Long Operations**: Poll job status or use WebSocket for updates
4. **Error Handling**: Always check response status codes
5. **Cleanup**: Delete old jobs and files to free storage
