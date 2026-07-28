"""Confidence tests."""

from app.rag.store import RetrievedChunk
from app.services.confidence import compute_confidence


def test_high_confidence() -> None:
    chunks = [
        RetrievedChunk(
            chunk_id="a",
            source="doc.md#one",
            heading="One",
            text="alpha",
            vector_score=0.9,
        ),
        RetrievedChunk(
            chunk_id="b",
            source="doc.md#two",
            heading="Two",
            text="beta",
            vector_score=0.85,
        ),
    ]

    confidence = compute_confidence(chunks, ["doc.md#one", "doc.md#two"])
    assert confidence == "High"
