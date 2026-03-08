from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import items
from app.core.config import settings
from app.logging.middleware import RequestLoggingMiddleware
from app.logging.setup import configure_logging
from app.storage.minio_client import MinioClient

# Configure structlog early
configure_logging()

app = FastAPI(title="LLM-Python-Fullstack-Project-Template API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(RequestLoggingMiddleware)

app.include_router(items.router)

@app.get("/health")
def health_check() -> dict[str, str]:
    storage_ok = MinioClient().check_health()
    return {
        "status": "ok",
        "storage": "ok" if storage_ok else "error"
    }
