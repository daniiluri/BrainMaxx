FROM python:3.14-slim

# Copy the uv binary from its official image instead of pip-installing it; pinned to match local dev.
COPY --from=ghcr.io/astral-sh/uv:0.11.16 /uv /bin/uv

WORKDIR /app

# Dependencies first, code second: Docker caches each layer, so editing code
# doesn't trigger a full reinstall — only lockfile changes do.
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

COPY . .

# Put the venv's bin/ first on PATH so `uvicorn` resolves to the installed one.
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8000

# 0.0.0.0, not 127.0.0.1: inside a container, loopback is unreachable from outside it.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
