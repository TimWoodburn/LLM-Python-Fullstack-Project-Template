from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # MinIO
    MINIO_ROOT_USER: str = "minioadmin"
    MINIO_ROOT_PASSWORD: str = "minioadmin"
    MINIO_ENDPOINT: str = "minio:9000"
    MINIO_BUCKET: str = "items"
    
    # Networking v2 (NAS/Remote)
    PUBLIC_URL: str = "localhost"
    MINIO_PUBLIC_ENDPOINT: str = "localhost:9000"

    # Backend
    BACKEND_PORT: int = 8000
    LOG_LEVEL: str = "info"
    LOG_FORMAT: str = "pretty"

settings = Settings()
