# Use a lightweight official Python image
FROM python:3.12-slim

# Install uv from a pre-built image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/

WORKDIR /app
COPY . /app

# Install dependencies using uv sync
# This respects the uv.lock file
RUN uv sync --frozen --no-cache

# Command to run the application using the venv-installed uvicorn
# Assuming your main FastAPI object is 'app' in 'main.py'
CMD ["/app/.venv/bin/uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]