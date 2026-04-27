# ============================================================
# Backend Dockerfile — uses uv for fast, reproducible installs
# ============================================================
FROM python:3.13-slim

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copy dependency files first (layer caching)
COPY pyproject.toml ./

# Copy lockfile and install dependencies (no dev deps, frozen)
COPY uv.lock ./
RUN uv sync --frozen --no-dev

# Copy application source
COPY app/ ./app/

# Create runtime directories
RUN mkdir -p data uploads

# Expose port
EXPOSE 8000

# Run with uvicorn
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
