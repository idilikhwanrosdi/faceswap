# FaceSwap Enterprise Web Application

An advanced, enterprise-level web interface for the FaceSwap application, providing a modern and user-friendly way to perform face swapping operations.

## Features

### Core Capabilities
- **User Management**: Secure authentication with JWT tokens
- **Project Organization**: Create and manage multiple faceswap projects
- **Job Orchestration**: Queue and monitor long-running operations
- **Real-time Updates**: WebSocket-based progress tracking
- **File Management**: Upload and organize source images/videos
- **Three-Stage Pipeline**:
  - **Extract**: Extract faces from images/videos
  - **Train**: Train custom face swap models
  - **Convert**: Apply trained models to swap faces

### Technical Features
- **Async Task Processing**: Celery-based job queue for scalability
- **Database Persistence**: PostgreSQL for data management
- **RESTful API**: FastAPI backend with automatic documentation
- **Modern Frontend**: React + TypeScript with Tailwind CSS
- **Containerized**: Full Docker Compose setup
- **Real-time Communication**: WebSocket support for live updates

## Architecture

```
┌─────────────────┐
│   React UI      │  - TypeScript, Tailwind CSS
│   (Frontend)    │  - React Router, Zustand
└────────┬────────┘
         │ HTTP/WebSocket
┌────────▼────────┐
│   FastAPI       │  - RESTful API
│   (Backend)     │  - JWT Auth
│                 │  - WebSocket
└────┬───────┬────┘
     │       │
┌────▼───┐ ┌▼────────┐
│ Postgres│ │ Redis   │
└─────────┘ └──┬──────┘
               │
         ┌─────▼──────┐
         │   Celery   │  - Task Queue
         │   Workers  │  - FaceSwap Jobs
         └────────────┘
```

## Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: ORM for database operations
- **Celery**: Distributed task queue
- **Redis**: Message broker and cache
- **PostgreSQL**: Relational database
- **JWT**: Secure authentication

### Frontend
- **React 19**: UI framework
- **TypeScript**: Type-safe JavaScript
- **Vite**: Fast build tool
- **Tailwind CSS**: Utility-first CSS
- **React Query**: Data fetching and caching
- **Zustand**: State management
- **React Router**: Navigation

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Git

### Installation

1. **Clone the repository** (if not already done):
   ```bash
   cd /home/user/faceswap
   ```

2. **Navigate to webapp directory**:
   ```bash
   cd webapp
   ```

3. **Configure environment variables**:
   ```bash
   cp backend/.env.example backend/.env
   cp frontend/.env.example frontend/.env
   ```

   Edit `backend/.env` and update:
   - `SECRET_KEY`: Change to a secure random string
   - `JWT_SECRET_KEY`: Change to a different secure random string
   - `ADMIN_EMAIL`: Your admin email
   - `ADMIN_PASSWORD`: Your admin password

4. **Start the application**:
   ```bash
   docker-compose up -d
   ```

5. **Access the application**:
   - **Frontend**: http://localhost:3000
   - **Backend API**: http://localhost:8000
   - **API Documentation**: http://localhost:8000/api/v1/docs

### Default Credentials
- **Email**: admin@example.com (or as configured)
- **Password**: changeme (or as configured)

## Development Setup

### Backend Development

1. **Install Python dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

2. **Set up database**:
   ```bash
   # Database will be created automatically on first run
   python -m app.main
   ```

3. **Run development server**:
   ```bash
   uvicorn app.main:app --reload
   ```

4. **Run Celery worker**:
   ```bash
   celery -A app.tasks.celery_app worker --loglevel=info
   ```

### Frontend Development

1. **Install Node dependencies**:
   ```bash
   cd frontend
   npm install
   ```

2. **Run development server**:
   ```bash
   npm run dev
   ```

3. **Build for production**:
   ```bash
   npm run build
   ```

## Usage Guide

### Creating a Project

1. Navigate to **Projects** page
2. Click **New Project**
3. Enter project name and description
4. Click **Create**

### Extracting Faces

1. Open a project
2. Go to **Extract** tab
3. Upload source images/videos
4. Configure extraction settings
5. Start extraction job

### Training a Model

1. Ensure you have extracted faces for both source (A) and destination (B)
2. Go to **Train** tab
3. Select face directories
4. Configure training parameters
5. Start training job
6. Monitor progress in real-time

### Converting Faces

1. Ensure you have a trained model
2. Go to **Convert** tab
3. Upload target images/videos
4. Select trained model
5. Configure conversion settings
6. Start conversion job

### Monitoring Jobs

- View all jobs in the **Jobs** page
- Click on a job to see detailed progress
- Real-time updates via WebSocket
- Cancel running jobs if needed

## API Documentation

The API is fully documented using OpenAPI/Swagger:
- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc

### Key Endpoints

#### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get tokens

#### Projects
- `GET /api/v1/projects` - List projects
- `POST /api/v1/projects` - Create project
- `GET /api/v1/projects/{id}` - Get project details
- `PUT /api/v1/projects/{id}` - Update project
- `DELETE /api/v1/projects/{id}` - Delete project

#### Jobs
- `GET /api/v1/jobs` - List jobs
- `POST /api/v1/jobs/extract` - Create extract job
- `POST /api/v1/jobs/train` - Create train job
- `POST /api/v1/jobs/convert` - Create convert job
- `GET /api/v1/jobs/{id}` - Get job details
- `POST /api/v1/jobs/{id}/cancel` - Cancel job

#### Files
- `POST /api/v1/files/upload/{project_id}/{folder}` - Upload files
- `GET /api/v1/files/list/{project_id}/{folder}` - List files
- `DELETE /api/v1/files/delete/{project_id}/{folder}/{filename}` - Delete file

#### WebSocket
- `WS /ws/jobs/{job_id}` - Real-time job updates

## Configuration

### Backend Configuration

Edit `backend/.env`:

```env
# Application
APP_NAME=FaceSwap Enterprise
DEBUG=False

# Security
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/faceswap

# Redis
REDIS_URL=redis://localhost:6379/0

# FaceSwap
FACESWAP_ROOT=/path/to/faceswap
GPU_ENABLED=True
MAX_CONCURRENT_JOBS=2
```

### Frontend Configuration

Edit `frontend/.env`:

```env
VITE_API_URL=http://localhost:8000
```

## Deployment

### Production Considerations

1. **Security**:
   - Change all default passwords
   - Use strong SECRET_KEY and JWT_SECRET_KEY
   - Enable HTTPS
   - Configure proper CORS origins

2. **Database**:
   - Use managed PostgreSQL service
   - Enable regular backups
   - Configure connection pooling

3. **Scaling**:
   - Add more Celery workers for parallel processing
   - Use load balancer for backend
   - Serve frontend via CDN

4. **Storage**:
   - Use S3-compatible storage for files
   - Configure file retention policies

5. **Monitoring**:
   - Set up logging (ELK stack, etc.)
   - Monitor Celery queue
   - Track API performance

## Troubleshooting

### Common Issues

**Database Connection Error**:
```bash
# Check if PostgreSQL is running
docker-compose ps postgres

# View logs
docker-compose logs postgres
```

**Celery Worker Not Processing Jobs**:
```bash
# Check worker status
docker-compose logs celery_worker

# Restart worker
docker-compose restart celery_worker
```

**Frontend Cannot Connect to Backend**:
- Verify `VITE_API_URL` in frontend `.env`
- Check CORS configuration in backend
- Ensure backend is running

**GPU Not Detected**:
- Install NVIDIA Docker runtime
- Configure GPU access in docker-compose
- Check CUDA compatibility

## Project Structure

```
webapp/
├── backend/
│   ├── app/
│   │   ├── api/          # API endpoints
│   │   ├── core/         # Core configuration
│   │   ├── models/       # Database models
│   │   ├── schemas/      # Pydantic schemas
│   │   ├── tasks/        # Celery tasks
│   │   └── main.py       # FastAPI application
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── lib/          # API client
│   │   ├── store/        # State management
│   │   ├── types/        # TypeScript types
│   │   └── App.tsx       # Main component
│   ├── package.json
│   ├── Dockerfile
│   └── .env.example
├── docker-compose.yml
└── README.md
```

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project follows the same license as the main FaceSwap repository.

## Support

For issues and questions:
- Check the [API Documentation](http://localhost:8000/api/v1/docs)
- Review this README
- Open an issue on GitHub

## Acknowledgments

Built on top of the excellent [FaceSwap](https://github.com/deepfakes/faceswap) project.
