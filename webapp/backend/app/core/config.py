"""Application configuration."""
from typing import List
from pydantic_settings import BaseSettings
from pydantic import AnyHttpUrl, EmailStr, validator


class Settings(BaseSettings):
    """Application settings."""

    # Application
    APP_NAME: str = "FaceSwap Enterprise"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    API_V1_PREFIX: str = "/api/v1"

    # Security
    SECRET_KEY: str
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Database
    DATABASE_URL: str
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 0

    # Redis
    REDIS_URL: str

    # Celery
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    # File Storage
    UPLOAD_DIR: str = "/data/uploads"
    MODEL_DIR: str = "/data/models"
    OUTPUT_DIR: str = "/data/outputs"
    MAX_UPLOAD_SIZE: int = 5368709120  # 5GB

    # FaceSwap
    FACESWAP_ROOT: str
    GPU_ENABLED: bool = True
    MAX_CONCURRENT_JOBS: int = 2

    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]

    @validator("CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v

    # Admin
    ADMIN_EMAIL: EmailStr
    ADMIN_PASSWORD: str

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
