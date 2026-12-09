import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, status

from database import engine
from logging_setup import setup_logging

setup_logging()
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    logger.info("Application starting")
    yield
    await engine.dispose()
    logger.info("Application stopped, database connections closed")


app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health():
    return {"status": status.HTTP_200_OK}
