"""Chunking tests."""

from app.rag.chunking import chunk_markdown


def test_chunk_markdown_by_heading() -> None:
    content = "# Intro\n\nHello\n\n## Limits\n\n100 requests per minute."
    chunks = chunk_markdown("api.md", content)

    assert len(chunks) == 2
    assert chunks[0].source == "api.md#intro"
    assert chunks[1].source == "api.md#limits"
