"""
Application API routes.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status

from app.core.logger import get_logger
from app.dependencies import get_query_service
from app.schemas.api import (
    HealthResponse,
    QueryRequest,
    QueryResponse,
)
from app.services.query_service import QueryService

logger = get_logger(__name__)

router = APIRouter()


# ----------------------------------------------------------------------
# Health
# ----------------------------------------------------------------------


@router.get(
    "/health",
    response_model=HealthResponse,
)
def health() -> HealthResponse:
    """
    Health check endpoint.
    """

    return HealthResponse(
        status="healthy",
    )


# ----------------------------------------------------------------------
# Query
# ----------------------------------------------------------------------


@router.post(
    "/query",
    response_model=QueryResponse,
    status_code=status.HTTP_200_OK,
)
def query(
    request: QueryRequest,
    query_service: QueryService = Depends(
        get_query_service,
    ),
) -> QueryResponse:
    """
    Answer a customer support question using RAG.
    """

    logger.info(
        "Received query",
        query=request.query,
    )

    try:

        return query_service.answer(request)

    except RuntimeError as exc:

        logger.exception(
            "Query processing failed",
            error=str(exc),
        )

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to generate response.",
        ) from exc

    except Exception:

        logger.exception(
            "Unexpected server error",
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error.",
        )