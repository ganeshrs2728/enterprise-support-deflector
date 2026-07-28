"""
Domain models used by the RAG pipeline.

These models are internal to the application and are NOT exposed via the
REST API.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field


# ============================================================================
# Raw Document
# ============================================================================


class Document(BaseModel):
    """
    Represents a Markdown document loaded from disk.
    """

    model_config = ConfigDict(frozen=True)

    document_id: str = Field(
        description="Unique document identifier."
    )

    filename: str = Field(
        description="Markdown filename."
    )

    path: Path = Field(
        description="Absolute file path."
    )

    title: str = Field(
        description="Document title."
    )

    content: str = Field(
        description="Complete markdown content."
    )


# ============================================================================
# Chunk Metadata
# ============================================================================


class ChunkMetadata(BaseModel):
    """
    Metadata associated with a semantic chunk.

    Stored inside ChromaDB.
    Used later for citations.
    """

    model_config = ConfigDict(frozen=True)

    document_id: str

    filename: str

    title: str

    section: str

    source: str

    chunk_index: int

    token_count: int


# ============================================================================
# Chunk
# ============================================================================


class DocumentChunk(BaseModel):
    """
    Represents one semantic chunk extracted from a document.
    """

    model_config = ConfigDict(frozen=True)

    chunk_id: str

    text: str

    metadata: ChunkMetadata


# ============================================================================
# Embedding
# ============================================================================


class EmbeddingRecord(BaseModel):
    """
    Represents one embedded document chunk.
    """

    chunk_id: str

    embedding: list[float]

    metadata: dict[str, Any]


# ============================================================================
# Retrieval
# ============================================================================


class SearchResult(BaseModel):
    """
    Represents one retrieved document chunk.
    """

    chunk: DocumentChunk

    score: float

    retrieval_method: Literal[
        "vector",
        "bm25",
        "hybrid",
    ]


class RetrievalResponse(BaseModel):
    """
    Response returned by the retriever.
    """

    query: str

    results: list[SearchResult]


# ============================================================================
# LLM Output
# ============================================================================


class LLMResponse(BaseModel):
    """
    Structured response produced by the LLM.
    """

    answer: str

    citations: list[str]

    confidence: Literal[
        "High",
        "Medium",
        "Low",
    ]

    escalate: bool

    reason: str | None = None