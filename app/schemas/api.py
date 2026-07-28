"""
REST API schemas.
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


# ============================================================================
# Query
# ============================================================================


class QueryRequest(BaseModel):
    """
    Customer support query.
    """

    query: str = Field(
        ...,
        min_length=3,
        description="Customer support question.",
    )


# ============================================================================
# Query Response
# ============================================================================


class QueryResponse(BaseModel):
    """
    Final response returned by the RAG service.
    """

    answer: str

    citations: list[str]

    confidence: float

    confidence_level: Literal[
        "High",
        "Medium",
        "Low",
    ]

    escalate: bool

    escalation_reason: str | None = None

    pii_detected: bool

    prompt_injection_detected: bool


# ============================================================================
# Health
# ============================================================================


class HealthResponse(BaseModel):
    """
    Health endpoint response.
    """

    status: str

    provider: str | None = None

    model: str | None = None