import os
from contextlib import asynccontextmanager

from fastapi import APIRouter, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import items
from app.logging.middleware import RequestLoggingMiddleware
from app.logging.setup import configure_logging
from app.storage.minio_client import MinioClient

# Configure structlog early
configure_logging()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Fail-fast if critical env vars are missing
    critical_vars = ["MINIO_ENDPOINT", "MINIO_ROOT_USER", "MINIO_ROOT_PASSWORD"]
    missing = [v for v in critical_vars if not os.getenv(v)]
    if missing:
        raise RuntimeError(f"Missing critical environment variables: {', '.join(missing)}")
    
    # Optional: Verify storage connectivity
    storage_ok = MinioClient().check_health()
    if not storage_ok:
        print("⚠️ WARNING: Storage connectivity failed during startup verification.")
    
    yield
    # Shutdown: Clean up if needed

app = FastAPI(
    title="LLM-Python-Fullstack-Project-Template API",
    lifespan=lifespan
)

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
