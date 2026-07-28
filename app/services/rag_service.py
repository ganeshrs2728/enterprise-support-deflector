"""Top-level RAG orchestration service."""

from __future__ import annotations

from collections.abc import Iterable

import structlog

from app.guardrails.detectors import inspect_query
from app.rag.chunking import Chunk, chunk_markdown
from app.rag.store import RetrievalStore, RetrievedChunk
from app.schemas.document import DocumentInput, IngestResponse, IngestedChunk
from app.schemas.query import QueryResponse
from app.services.confidence import compute_confidence
from app.services.llm_service import LLMService

logger = structlog.get_logger(__name__)

SAFE_ESCALATION_MESSAGE = (
    "The requested information cannot be safely resolved from our current documentation. "
    "Please escalate to human support."
)


class RagService:
    """Owns ingestion, retrieval, guardrails, and generation flow."""

    def __init__(self) -> None:
        self._store = RetrievalStore()
        self._llm = LLMService()

    def ingest_documents(self, documents: list[DocumentInput]) -> IngestResponse:
        """Ingest Markdown documents into the retrieval index."""
        all_chunks: list[Chunk] = []
        for document in documents:
            all_chunks.extend(chunk_markdown(document.filename, document.content))

        self._store.ingest(all_chunks)

        return IngestResponse(
            documents_ingested=len(documents),
            chunks_ingested=len(all_chunks),
            chunks=[
                IngestedChunk(chunk_id=chunk.chunk_id, source=chunk.source, heading=chunk.heading)
                for chunk in all_chunks
            ],
        )

    def answer_query(self, query: str) -> QueryResponse:
        """Run the full guarded RAG pipeline."""
        guardrail = inspect_query(query)
        retrieved = self._store.retrieve(guardrail.sanitized_query)

        if guardrail.escalate or not retrieved:
            return QueryResponse(
                answer=SAFE_ESCALATION_MESSAGE,
                citations=[],
                confidence="Low",
                escalate=True,
                guardrail_flags=guardrail.flags or ["retrieval:no_documents"],
            )

        context = _build_context(retrieved)
        llm_payload = self._llm.answer(guardrail.sanitized_query, context)
        citations = _normalize_citations(llm_payload.get("citations", []))
        confidence = compute_confidence(retrieved, citations)
        escalate = confidence == "Low" or bool(guardrail.flags)

        answer = llm_payload["answer"]
        if escalate:
            answer = SAFE_ESCALATION_MESSAGE

        return QueryResponse(
            answer=answer,
            citations=citations if not escalate else [],
            confidence=confidence,
            escalate=escalate,
            guardrail_flags=guardrail.flags,
        )


def _build_context(chunks: list[RetrievedChunk]) -> str:
    parts: list[str] = []
    for chunk in chunks:
        parts.append(f"[{chunk.source}]\n{chunk.text}")
    return "\n\n".join(parts)


def _normalize_citations(values: Iterable[object]) -> list[str]:
    citations: list[str] = []
    for value in values:
        if isinstance(value, str) and value not in citations:
            citations.append(value)
    return citations
