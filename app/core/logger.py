"""
Structured logging configuration.

Provides:
- Human-readable logs during development
- JSON structured logs in production
- Context-aware logging using structlog
"""

from __future__ import annotations

import logging
import sys

import structlog

from app.core.config import settings


def configure_logging(level: str | None = None) -> None:
    """
    Configure application logging.

    Development:
        Pretty coloured console logs.

    Production:
        Structured JSON logs.
    """

    log_level = (level or settings.log_level).upper()

    timestamper = structlog.processors.TimeStamper(
        fmt="iso",
        utc=True,
    )

    shared_processors = [
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        timestamper,
        structlog.processors.StackInfoRenderer(),
        structlog.processors.format_exc_info,
    ]

    renderer = (
        structlog.dev.ConsoleRenderer(colors=True)
        if settings.app_env == "development"
        else structlog.processors.JSONRenderer()
    )

    # Prevent duplicate log handlers
    root_logger = logging.getLogger()
    root_logger.handlers.clear()

    logging.basicConfig(
        level=getattr(logging, log_level, logging.INFO),
        format="%(message)s",
        stream=sys.stdout,
    )

    structlog.configure(
        processors=[
            *shared_processors,
            renderer,
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str | None = None) -> structlog.stdlib.BoundLogger:
    """
    Return a configured logger.

    Parameters
    ----------
    name:
        Usually __name__

    Example
    -------
    >>> logger = get_logger(__name__)
    >>> logger.info("Application started")
    """

    return structlog.get_logger(name)


def bind_request_context(
    *,
    request_id: str | None = None,
    workspace_id: str | None = None,
    correlation_id: str | None = None,
) -> None:
    """
    Bind contextual information to the current request.

    Every log emitted after calling this function
    automatically contains these values.

    Example
    -------
    {
        "request_id":"abc123",
        "workspace_id":"ws_1001",
        "correlation_id":"corr_xyz",
        "event":"Retrieved documents"
    }
    """

    values: dict[str, str] = {}

    if request_id:
        values["request_id"] = request_id

    if workspace_id:
        values["workspace_id"] = workspace_id

    if correlation_id:
        values["correlation_id"] = correlation_id

    if values:
        structlog.contextvars.bind_contextvars(**values)


def clear_request_context() -> None:
    """
    Clear request-scoped logging context.

    Should be called after every HTTP request.
    """

    structlog.contextvars.clear_contextvars()


# Configure logging immediately on import.
configure_logging()