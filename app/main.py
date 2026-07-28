# """FastAPI application entrypoint."""

# from fastapi import FastAPI

# from app.api.routes import router
# from app.core.config import get_settings
# from app.core.logging import configure_logging


# def create_app() -> FastAPI:
#     """Build and configure the FastAPI application."""
#     settings = get_settings()
#     configure_logging(settings.log_level)

#     app = FastAPI(
#         title=settings.app_name,
#         version="0.1.0",
#         description="Enterprise support deflector RAG service.",
#     )
#     app.include_router(router)
#     return app


# app = create_app()

"""
Application entry point.
"""

from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import router
from app.bootstrap import initialize_application
from app.core.logger import configure_logging, get_logger

# ----------------------------------------------------------------------
# Logging
# ----------------------------------------------------------------------

configure_logging()

logger = get_logger(__name__)


# ----------------------------------------------------------------------
# Application Lifespan
# ----------------------------------------------------------------------


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Initialize application resources during startup.
    """

    logger.info("Starting Enterprise Support Deflector")

    initialize_application()

    logger.info("Application startup complete")

    yield

    logger.info("Application shutdown complete")


# ----------------------------------------------------------------------
# FastAPI Application
# ----------------------------------------------------------------------

app = FastAPI(
    title="Enterprise Customer Support Deflector",
    description=(
        "Production-grade Retrieval-Augmented Generation (RAG) "
        "service for enterprise customer support."
    ),
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# ----------------------------------------------------------------------
# Routes
# ----------------------------------------------------------------------

app.include_router(router)
