FROM python:3.10-slim-bullseye AS builder

WORKDIR /app
COPY pyproject.toml .

# Create virtualenv and install dependencies
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
# Install all required dependencies including test extras for tester profile
RUN pip install --upgrade pip && pip install .[test]

FROM python:3.10-slim-bullseye AS runtime
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*
COPY --from=builder /opt/venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

COPY app/ /app/app/
COPY tests/ /app/tests/
COPY pyproject.toml /app/

RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000
# By default start the API. The tester profile overrides this CMD.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
