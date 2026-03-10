[LLM-Python-Fullstack-Project-Template](../../README.md) > [Development](README.md) > Testing Strategy
> *Version: 1.6.1 | Last Updated: 2026-03-10*

# Testing Strategy

This project employs a **containerized testing strategy** to ensure reliability, reproducibility, and environment consistency. By running tests within the Docker network, we validate the exact runtime environment used in production, avoiding "works on my machine" issues.

## 1. Infrastructure: The `tester` Service

We utilize dedicated Docker services for validation, isolated from the production runtime.

```mermaid
graph TD
    subgraph "Codebase"
        Src[Source Code\n./app]
    end

    subgraph "Validation Tier"
        Quality[Quality Container\n(Ruff, Mypy)]
        Tester[Tester Container\n(Pytest)]
        E2E[E2E Container\n(Playwright)]
    end

    subgraph "Runtime Tier"
        Backend[FastAPI Service]
        Nginx[Nginx Proxy]
    end

    Src -->|Mount| Quality
    Src -->|Mount| Tester
    Src -->|Mount| E2E
    
    Tester -->|Unit/Int| Src
    E2E -->|HTTP| Nginx
    E2E -->|Health| Backend
```

*   **Base Image**: Builds from the core backend service environment.
*   **Network**: Shares the default bridge network with other application services.
*   **Volume**: Mounts the source directory for live code updates during test runs.

## 2. Running Tests

To execute the backend test suite, run the following command from the project root:

```bash
docker compose run --rm tester make test
```

### 2.1 Code Coverage

Verification of test coverage is available via `pytest-cov`.

```bash
docker compose run --rm tester pytest --cov=app --cov-report=term-missing
```

## 3. Test Categories

The backend test suite covers the following critical pillars:

### A. Core Business Logic
*   **Goal**: Ensure the primary domain logic and algorithms execute correctly.
*   **Checks**: State mutations, data processing, edge cases.

### B. API Integration
*   **Goal**: Verify HTTP endpoints, routing, and data serialization.
*   **Checks**: Status codes, JSON payload structure, Pydantic/schema validation.

### C. Infrastructure & Storage
*   **Goal**: Verify robustness of persistent storage layers (e.g., Postgres, Redis, S3/MinIO).
*   **Checks**: CRUD operations, connection resilience, connection pool management.

### D. Security & Auth
*   **Goal**: Verify access controls and vulnerability prevention.
*   **Checks**: JWT validation, Role-Based Access Control (RBAC), SQL injection prevention.

### E. Frontend / End-to-End (Playwright)
*   **Goal**: Validate the full browser-to-backend user journey.
*   **Checks**: UI state, form submissions, DOM interactions, API mocking vs. live integration.

#### E.1 Container Performance & Windows/WSL
Running Playwright inside a Linux container mounted to a Windows or Mac host incurs significant file-system overhead (I/O latency). To prevent "Ghost Failures" or flaky timeouts:
1.  **Strict Worker Limit**: Always use `workers: 1` in the `playwright.config.ts` for containerized runs to prevent race conditions on volume-mounted assets.
2.  **Increased Timeouts**: Use a minimum `timeout: 30000` (30s) for assertions and global navigation.
3.  **Wait Conditions**: Favor `waitUntil: 'networkidle'` to ensure assets are fully loaded across the Docker bridge before interaction.

## 4. Best Practices & Conventions

To ensure test reliability and prevent resource leaks, all tests MUST adhere to the following:

1.  **Unique Naming**: All persistent test artifacts (database rows, buckets, etc.) must use a prefixed, unique name or UUID to prevent cross-test collisions.
2.  **Cleanup**: Tests that create persistent resources **MUST** use test fixtures (e.g., Pytest `yield` fixtures) or `try...finally` blocks to ensure deletion, even if assertions fail mid-test.
3.  **Isolation**: Tests should not rely on the state of previous tests; each test should run in a clean, deterministic environment.

## 5. Verification Tools

We maintain a set of standalone scripts in the `utilities/` directory for verification tasks.

*   **`verify_docs.py`**:
    *   **Goal**: Ensure documentation quality and navigation integrity.
    *   **Checks**: Validates internal links, breadcrumbs, footers, and Markdown structure.

## 6. Code Quality Gates & Versioning

### A. Early Quality Enforcement
Code quality checks are used as a continuous "sensor" during development, especially when working with LLM-generated code.
*   **Linting & Typing**: Standardized Python tools (e.g., `ruff`, `mypy`) must be integrated from day one.
*   **Coverage Targets**: Test coverage (via `pytest-cov`) must be explicitly measured along with every test run. The project should strive for high line coverage on new feature increments.

### B. Versioning and Release Protocol
The project strictly follows Semantic Versioning (`x.x.x`).

Before any code is pushed to the central repository or the software is up-issued to a new version tag, the following strict pre-flight checks must pass:
1.  **Format and Lint**: All codebase additions must pass automated linters and formatters without warnings or errors.
2.  **Unit & Integration Tests**: The entire containerized test suite (`docker compose run --rm tester make test`) must pass flawlessly.
3.  **Coverage Threshold**: The generated coverage report must meet or exceed the established organizational thresholds.

---

[Back to Development](README.md) | [Back to Documentation Index](../../README.md)
