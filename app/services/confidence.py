"""Confidence scoring."""

from typing import Literal

from app.rag.store import RetrievedChunk


ConfidenceLabel = Literal["High", "Medium", "Low"]


def compute_confidence(chunks: list[RetrievedChunk], citations: list[str]) -> ConfidenceLabel:
    """Compute confidence based on retrieval strength and citation coverage."""
    if not chunks:
        return "Low"

    vector_scores = [chunk.vector_score for chunk in chunks if chunk.vector_score is not None]
    avg_vector = sum(vector_scores) / len(vector_scores) if vector_scores else 0.0
    unique_sources = {chunk.source for chunk in chunks}
    citation_coverage = len(set(citations) & unique_sources) / max(len(unique_sources), 1)

    if avg_vector >= 0.80 and len(unique_sources) >= 2 and citation_coverage >= 0.5:
        return "High"
    if avg_vector >= 0.60 and len(unique_sources) >= 1 and citation_coverage >= 0.34:
        return "Medium"
    return "Low"
