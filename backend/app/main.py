"""FastAPI entry point for the modular monolith."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Run once on startup and once on shutdown, independently of the database."""
    logger.info("Starting %s", app.title)
    try:
        yield
    finally:
        logger.info("Stopped %s", app.title)


def create_app() -> FastAPI:
    """Create a fresh application for Uvicorn or an isolated test."""
    application = FastAPI(title="Shopee Clone API", lifespan=lifespan)

    @application.get("/health", tags=["System"])
    async def health() -> dict[str, str]:
        """Check that the API is serving requests without requiring credentials."""
        return {"status": "ok"}

    return application


app = create_app()
