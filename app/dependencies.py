"""
Application dependency providers.

Provides singleton instances of services used throughout the
application.
"""

from __future__ import annotations

from functools import lru_cache

from app.bootstrap import get_bm25_retriever
from app.guardrails.engine import GuardrailEngine
from app.rag.embedding import EmbeddingService
from app.rag.retriever import HybridRetriever
from app.rag.vectordb import VectorRepository
from app.services.llm_service import LLMService
from app.services.query_service import QueryService


# ----------------------------------------------------------------------
# Core Services
# ----------------------------------------------------------------------


@lru_cache(maxsize=1)
def get_embedding_service() -> EmbeddingService:
    """Return singleton embedding service."""
    return EmbeddingService()


@lru_cache(maxsize=1)
def get_vector_repository() -> VectorRepository:
    """Return singleton vector repository."""
    return VectorRepository()


@lru_cache(maxsize=1)
def get_llm_service() -> LLMService:
    """Return singleton LLM service."""
    return LLMService()


@lru_cache(maxsize=1)
def get_guardrail_engine() -> GuardrailEngine:
    """Return singleton guardrail engine."""
    return GuardrailEngine()


# ----------------------------------------------------------------------
# Retrieval
# ----------------------------------------------------------------------


@lru_cache(maxsize=1)
def get_hybrid_retriever() -> HybridRetriever:
    """Return singleton hybrid retriever."""

    return HybridRetriever(
        vector_repository=get_vector_repository(),
        embedding_service=get_embedding_service(),
        bm25_retriever=get_bm25_retriever(),
    )


# ----------------------------------------------------------------------
# Query Service
# ----------------------------------------------------------------------


@lru_cache(maxsize=1)
def get_query_service() -> QueryService:
    """Return singleton query service."""

    return QueryService(
        retriever=get_hybrid_retriever(),
        llm_service=get_llm_service(),
        guardrail_engine=get_guardrail_engine(),
    )