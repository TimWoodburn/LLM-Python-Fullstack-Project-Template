# app

 A ready-to-clone, `docker compose up`-deployable fullstack template that proves every layer of the stack is wired together and testable from day one. Delete the demo domain and replace it with your own.


This repository serves as a starting template for new projects primarily generated or heavily assisted by Large Language Models (LLMs). It contains boilerplate documentation, standards, and verification utilities to ensure high quality from day one.

> **Note to Engineer:** This template is a strict, generic baseline. Depending on the context of your specific implementation (e.g., a heavy FastAPI web service vs. a data processing cron job), you are expected to manually amend the dependencies, adjust the Docker configuration, and supply your own organizational adoption/HR policies to suit your project.

## Quick Start (Appliance-Grade)

This template achieves **100% Host Isolation**. You do not need Python, Node, or Pip installed on your machine. **Docker is the only requirement.**

**1. Initialize the project:**
- **Windows:** `.\setup.ps1`
- **Linux/Mac:** `./setup.sh`
- **Manual:** `make setup`

**2. Start the stack:**
`docker compose --profile dev up -d`

1. **Initialize Environment**
   ```bash
   make setup
   ```
   *Note: If you have an existing `.env`, ensure it is synced with `.env.example` to avoid breaking the networking proxy.*

2. **Start the Stack**
   ```bash
   docker compose --profile dev up -d --build
   ```
   *Access the UI at http://localhost*

3. **Run Quality Gate**
   ```bash
   docker compose --profile quality run --rm quality sh -c "ruff check . && mypy ."
   ```

4. **Run E2E Tests**
   ```bash
   docker compose --profile e2e run --rm playwright
   ```

## What's Included

### 1. Governance (`docs/governance/`)
* **`llm_preferences.md`**: Default architectural and testing preferences given to LLMs to ensure code conforms to enterprise standards (Containerized Testing, Async Management, Decoupled Logic). Includes contextual escape hatches for heavy web frameworks.
* **`architecture.md`**: (Located in `docs/`) A high-level visual and textual overview of the system topology and deployment principles.

### 2. Standards (`docs/development/`)
* **`coding_standards.md`**: Unforgiving complexity and readability limits for Python and TypeScript code.
* **`frontend_code_quality.md`**: Guide for a strict TS/ESLint frontend tooling stack.
* **`networking.md`**: Guide for container service discovery and the "Localhost Disjoint".
* **`documentation_standards.md`**: Rules for structural documentation elements.
* **`logging.md`**: Structured logging setup, `request_id` correlation, and agent-assisted debug commands.
* **`quality_gate.md`**: Ten-check quality gate — lint, types, security, CVE, secrets, licences, and dual SBOM (CycloneDX + SPDX).
* **`testing_strategy.md`**: A conceptual framework outlining containerized testing, coverage, and best practices.
* **`utilities.md`**: A guide to using the validation/metric scripts provided in the `utilities/` folder.

### 3. Utilities (`utilities/`)
* **`verify_docs.py`**: A python script that asserts all documentation follows the documentation_standards, including link checks, mermaid checks, and structural verification.
* **`add_version_tags.py`**: A helper script to keep document versions up-to-date.
* **`requirements.txt`**: Python requirements for the utility scripts.
