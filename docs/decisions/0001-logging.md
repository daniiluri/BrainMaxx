# 0001. Logging: stdlib `logging` to stdout

- Status: Accepted
- Date: 2026-12-09

## Context

The backend needs logs for debugging and, later, for running in production.
Uvicorn and SQLAlchemy already log through Python's stdlib `logging`.
The API runs in Docker, which collects whatever a container writes to stdout.

## Decision

- Use stdlib `logging`, configured once with `logging.config.dictConfig` in
  `backend/logging_setup.py`, called at the top of `main.py`.
- One `StreamHandler` on the root logger writes to stdout. No log files.
- Plain text format: `time - logger name - level - message`.
- Level comes from the `LOG_LEVEL` setting (default `INFO`) and is set on both
  the root logger and the handler, so third-party loggers with their own level
  (e.g. uvicorn) are filtered too.
- Uvicorn's own handlers are removed; its records propagate to root and use our format.
- Each module that logs uses `logging.getLogger(__name__)`.

## Consequences

- One place controls the format and level for our code and all libraries.
- No new dependency.
- Logs are human-readable but not machine-queryable. When logs are collected by
  an aggregator, switch the formatter to JSON (e.g. `python-json-logger`);
  call sites do not change.
