# ---- Base image ----
FROM python:3.12-slim

# ---- Environment ----
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# ---- Install uv ----
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# ---- App directory ----
WORKDIR /app

# ---- Install dependencies (cached layer) ----
COPY pyproject.toml ./
RUN uv sync --no-dev --no-install-project

# ---- Copy source ----
COPY . .

# ---- Install project ----
RUN uv sync --no-dev

# ---- Runtime ----
EXPOSE 8000
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
