"""FastAPI entry point for the modular monolith."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import router as api_router
from app.core.config import Settings
from app.core.exceptions import register_exception_handlers
from app.core.logging import configure_logging

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Run once on startup and once on shutdown, independently of the database."""
    logger.info("Starting %s", app.title)
    try:
        yield
    finally:
        logger.info("Stopped %s", app.title)


def create_app(settings: Settings | None = None) -> FastAPI:
    """Create a fresh application for Uvicorn or an isolated test."""
    settings = settings or Settings()
    configure_logging(settings.log_level)
    application = FastAPI(title=settings.app_name, lifespan=lifespan)
    register_exception_handlers(application)
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
        allow_headers=["Authorization", "Content-Type"],
    )
    application.include_router(api_router)

    @application.get("/health", tags=["System"])
    async def health() -> dict[str, str]:
        """Check that the API is serving requests without requiring credentials."""
        return {"status": "ok"}

    return application


app = create_app()
