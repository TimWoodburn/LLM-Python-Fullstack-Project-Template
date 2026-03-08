FROM python:3.10-slim-bullseye

WORKDIR /app

# ── System dependencies ────────────────────────────────────────────────────────
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    jq \
    dos2unix \
    git \
    cloc \
    && rm -rf /var/lib/apt/lists/*

# ── Syft — SPDX SBOM generator (Anchore) ──────────────────────────────────────
ARG SYFT_VERSION=v1.42.1
RUN curl -sSfL https://raw.githubusercontent.com/anchore/syft/main/install.sh \
    | sh -s -- -b /usr/local/bin ${SYFT_VERSION}

# ── Python quality tools ───────────────────────────────────────────────────────
COPY quality/requirements.txt .
RUN pip install --no-cache-dir --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt

# ── Entrypoint ─────────────────────────────────────────────────────────────────
COPY quality_gate.py /usr/local/bin/quality_gate.py
RUN dos2unix /usr/local/bin/quality_gate.py && \
    chmod +x /usr/local/bin/quality_gate.py

# Output artefacts are written to /output
VOLUME ["/output"]

CMD ["/usr/local/bin/quality_gate.py"]
