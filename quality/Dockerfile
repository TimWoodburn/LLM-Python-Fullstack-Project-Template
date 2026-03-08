FROM python:3.10-slim

WORKDIR /workspace

COPY pyproject.toml /tmp/
RUN pip install ruff mypy && \
    pip install fastapi boto3 structlog pydantic-settings python-multipart pytest-cov boto3-stubs

# Copy only the necessary config files first if they exist
# (Or we just run it against the mounted volume)

CMD ["sh", "-c", "ruff check --no-cache . && mypy --cache-dir=/tmp/.mypy_cache ."]
