"""Confidence scoring."""

from typing import Literal

from app.rag.store import RetrievedChunk

ConfidenceLabel = Literal["High", "Medium", "Low"]

UNSUPPORTED_ANSWER = (
    "the requested information cannot be determined from our current documentation."
)


def compute_confidence(
    answer: str,
    chunks: list[RetrievedChunk],
    citations: list[str],
) -> ConfidenceLabel:
    """
    Compute confidence using both retrieval evidence and
    the generated answer.
    """

    answer_lower = answer.lower().strip()

    # Unsupported answer should always be Low confidence.
    if UNSUPPORTED_ANSWER in answer_lower:
        return "Low"

    if not chunks:
        return "Low"

    vector_scores = [
        chunk.vector_score
        for chunk in chunks
        if chunk.vector_score is not None
    ]

    if not vector_scores:
        return "Low"

    avg_vector = sum(vector_scores) / len(vector_scores)

    unique_sources = {chunk.source for chunk in chunks}

    citation_coverage = (
        len(set(citations) & unique_sources)
        / max(len(unique_sources), 1)
    )

    # Strong retrieval + multiple supporting sources
    if (
        avg_vector >= 0.80
        and len(unique_sources) >= 2
        and citation_coverage >= 0.50
    ):
        return "High"

    # Reasonable retrieval
    if (
        avg_vector >= 0.60
        and len(unique_sources) >= 1
        and citation_coverage >= 0.34
    ):
        return "Medium"

    return "Low"