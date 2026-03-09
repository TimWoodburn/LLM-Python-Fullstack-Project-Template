from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware

from app.api import items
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

api_router = APIRouter(prefix="/api")
api_router.include_router(items.router)

@api_router.get("/health")
def health_check() -> dict[str, str]:
    storage_ok = MinioClient().check_health()
    return {
        "status": "ok",
        "storage": "ok" if storage_ok else "error"
    }

app.include_router(api_router)
