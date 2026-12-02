# BrainMaxx
Course materials (lecture files, notes, question lists) → cited answers, study plans toward a deadline, per-topic progress tracking. Exam prep is the first use case.
New feature ideas go to the Backlog, not into the current week.

# Stack
- backend/: FastAPI, Pydantic v2, SQLAlchemy 2.0 async, Alembic, PostgreSQL + pgvector, Redis
- frontend/: React + TypeScript (Vite), TanStack Query, API types generated from OpenAPI

# Commands (run from backend/)
- Tests: uv run pytest
- One test: uv run pytest tests/path/test_file.py::test_name
- Lint + format: uv run ruff check . && uv run ruff format .
- Types: uv run pyright
- New migration: uv run alembic revision --autogenerate -m "msg"

# Conventions
- Modern APIs only: SQLAlchemy 2.0 select() style, Pydantic v2 (model_config, field_validator). No Query API, no v1 validators.
- Decision records: docs/decisions/NNNN-title.md
