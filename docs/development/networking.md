[LLM-Python-Fullstack-Project-Template](../../README.md) > [Development](README.md) > Networking
> *Version: 1.6.2 | Last Updated: 2026-03-10*

# Container Networking & Service Discovery

## 1. Network Topology

The following diagram illustrates the boundary between the User's browser (External) and the Docker Compose network (Internal).

```mermaid
graph LR
    subgraph "External (Host/Internet)"
        Browser[User Browser]
    end

    subgraph "Internal (Docker Mesh)"
        Nginx[Nginx Proxy\n:80]
        API[Backend API\n:8000]
        Storage[MinIO\n:9000]
    end

    Browser -->|http://localhost| Nginx
    Nginx -->|http://backend:8000| API
    Nginx -->|http://minio:9000| Storage
    API -->|http://minio:9000| Storage
```

## 2. The Execution Boundary (Host vs. Container)

To maintain environment integrity, you must distinguish between your **Terminal** (Host) and the **Runtime** (Container).

| Context | Purpose | Allowed Commands |
| --- | --- | --- |
| **Host Terminal** | Orchestration & Git | `make setup`, `docker compose up`, `git commit` |
| **Microservice Container** | Runtime Logic | `app.main:app`, `logger.info()`, `Storage.save()` |
| **Validation Container** | Quality & Testing | `ruff check`, `pytest`, `playwright test` |

> [!IMPORTANT]
> **NEVER** run `pip install`, `npm install`, or `pytest` directly on your host. This causes "Host Contamination" and breaks the template's portability.

## 3. Docker Service Names
Inside a `docker-compose` network, containers do not reach each other via `localhost`. Instead, they use the **Service Name** defined in `docker-compose.yml`.

| Context | Address | Default Port |
| --- | --- | --- |
| **Internal (Container-to-Container)** | `http://backend:8000` | 8000 / 9000 |
| **External (Host-to-Container - Dev)** | `http://localhost:8000` | 8000 / 9000 |
| **External (Host-to-Container - Test)** | `http://localhost:8100` | 8100 / 9100 |
| **External (Host-to-Container - E2E)** | `http://localhost:8200` | 8200 / 9200 |

### Example: Backend calling MinIO
If your backend needs to talk to a MinIO container named `minio` in your compose file:
- **WRONG:** `endpoint_url="http://localhost:9000"`
- **RIGHT:** `endpoint_url="http://minio:9000"`

## 4. Transparent Proxying (The Gateway Pattern)

This template utilizes a **Transparent Proxy** strategy. 

*   **Public Gateway**: Nginx listens on port 80 and passes all `/api` traffic directly to the backend without rewriting or stripping prefixes.
*   **Backend Native Hosting**: The FastAPI backend natively includes an `/api` router. This ensures that a request like `http://localhost/api/health` looks exactly the same to the Backend as it does to the Browser.

This approach is **Robust** because it eliminates brittle Nginx rewrite rules and ensures that service discovery behavior is identical across all environments (Dev, Test, E2E).

### 4.1. The "Doubled Prefix" Trap (Hazard)
While robust, the Transparent Proxy pattern introduces a common configuration error: **Redundant Path Segments**.

If your Nginx config proxies `/api` and your Backend `APIRouter` also defines a prefix of `/api`, the actual endpoint will become `http://localhost/api/api/v1/...`.
*   **The Symptom**: Browser calls to `/api/health` return 404, while calls to `/api/api/health` return 200.
*   **The Fix**: Ensure your `APIRouter` in the backend is the **only** place defining software versioning/domain prefixes, while Nginx handles the **Gateway** prefix.

> [!TIP]
> **Lifespan Fail-Fast**: The Backend includes a `lifespan` startup check that verifies critical environment variables are loaded. If the service is misconfigured, it will refuse to start, preventing silent 404s or runtime connection errors.

---

## 5. The Browser Proxy Trap
If you are using a Frontend (React/Vue) or a Proxy (Nginx), remember:
- **Server-side calls** (e.g., Python `requests`) use **Service Names** (`http://backend`).
- **Client-side calls** (e.g., Browser `fetch`) use **Published Ports** (`http://localhost:8000`) or the Public Proxy URL.

## 6. Environment Variable Pattern
Always use environment variables for service URLs to allow seamless transition between local, Docker, and Production environments.

```python
# app/config.py
DATABASE_URL = os.getenv("DATABASE_URL", "mongodb://localhost:27017")
```

In `docker-compose.yml`:
```yaml
services:
  app:
    environment:
      - DATABASE_URL=mongodb://db:27017
```

## 4. NAS & Remote Deployment (The "Split-Horizon" Challenge)

When deploying this template to a remote network device (e.g., a NAS or Raspberry Pi), you will encounter a **Split-Horizon** connectivity issue:

1.  **Browser**: Sees the NAS at `192.168.1.50`.
2.  **Container**: Sees MinIO at `minio:9000` (Internal Docker network).

If the backend generates a pre-signed URL for `http://minio:9000`, your browser will fail to resolve it.

### The Solution: Public Endpoints
Update your `.env` on the NAS with the following mapping:
```bash
# Internal communication (stays as is)
MINIO_ENDPOINT=minio:9000

# External/Browser communication (Update to NAS IP)
PUBLIC_URL=192.168.1.50
MINIO_PUBLIC_ENDPOINT=192.168.1.50:9000
```

The application logic must prioritize these **Public Endpoints** when generating links meant for the browser.

### The Implementation: `URLTranslator`
To simplify this, use the `URLTranslator` utility provided in the backend core:

```python
from app.core import url_translator

# Inside an API endpoint or service:
internal_url = "http://minio:9000/bucket/item.json"
public_url = url_translator.to_public(internal_url) # Returns http://localhost:9000/...
```

This utility ensures that Docker service names are used for backend-to-backend calls, while browser-compatible hostnames are used for client-facing links.

---
[Back to Development Index](README.md) | [Back to Documentation Index](../../README.md)
