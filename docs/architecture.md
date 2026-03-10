[LLM-Python-Fullstack-Project-Template](../README.md) > Architecture Overview
> *Version: 1.6.2 | Last Updated: 2026-03-10*

# System Architecture

This document describes the high-level architecture of the app template. It follows a container-first, decoupled approach to ensure maximum maintainability and AI-readiness.

## 1. System Context Diagram

The following diagram illustrates the primary components of the system and how they interact through the Nginx reverse proxy.

```mermaid
graph TD
    User((User/Browser))
    
    subgraph "Docker Compose Mesh"
        Nginx[Nginx Proxy\n:80]
        Frontend[React Frontend\n:3000]
        Backend[FastAPI Backend\n:8000]
        MinIO[MinIO Object Storage\n:9000]
    end

    User -->|HTTP/S| Nginx
    Nginx -->|Proxy /| Frontend
    Nginx -->|Proxy /api| Backend
    Backend -->|S3 API| MinIO
```

## 2. Core Components

### A. Nginx Reverse Proxy
Acts as the unified entry point for all traffic. It handles:
- **Routing**: Directing `/api/*` to the backend. This is a **Transparent Proxy**; the backend natively handles the `/api` prefix, ensuring consistency between internal and external service discovery.
- **Security**: Centralizing SSL termination (if configured) and hiding internal port complexity.
- **Static Assets**: Serving the bundled frontend in production mode.

### B. React Frontend
A modern Vite-powered SPA that provides the user interface.
- **State Management**: Uses standard React hooks and a custom `logger.ts` for consistent tracing.
- **Service Discovery**: Dynamically resolves its API base URL via environment variables, defaulting to relative paths for transparent proxying.

### C. FastAPI Backend
The core business logic layer.
- **RESTful API**: Exposes endpoints for resource management (e.g., Items).
- **Middleware**: Implements structured logging and request-tracking (`X-Request-ID`).
- **Storage Abstraction**: Interacts with object storage using a decoupled client pattern.

### D. MinIO Storage
An S3-compatible object storage server.
- **Persistence**: Stores all non-relational data and file uploads.
- **Initialization**: Automated via a sidecar container (`minio_init`) to ensure buckets exist on startup.

## 3. Deployment Principles
1. **Container Isolation**: No service relies on the host OS runtime.
2. **Stateless Logic**: All state is persisted in MinIO or databases, allowing the application containers to be ephemeral.
3. **Internal Service Discovery**: Services talk to each other using Docker Compose service names, never hardcoded IPs.

---
[Back to Documentation Index](../README.md)
