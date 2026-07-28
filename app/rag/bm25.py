"""
BM25 keyword search.

Provides sparse keyword retrieval over semantic chunks.
"""

from __future__ import annotations

import re
from typing import List

from rank_bm25 import BM25Okapi

from app.core.logger import get_logger
from app.schemas.document_rag import DocumentChunk

logger = get_logger(__name__)


class BM25Retriever:
    """
    Keyword-based retrieval using BM25.

    This complements semantic vector search and improves retrieval
    for exact terms such as:

    - HTTP 429
    - API Key
    - OAuth
    - Webhook
    """

    def __init__(self) -> None:
        self._bm25: BM25Okapi | None = None
        self._chunks: list[DocumentChunk] = []

    # ------------------------------------------------------------------ #
    # Build Index
    # ------------------------------------------------------------------ #

    def build_index(
        self,
        chunks: list[DocumentChunk],
    ) -> None:
        """
        Build BM25 search index.
        """

        logger.info(
            "Building BM25 index",
            chunks=len(chunks),
        )

        self._chunks = chunks

        corpus = [
            self._tokenize(chunk.text)
            for chunk in chunks
        ]

        self._bm25 = BM25Okapi(corpus)

        logger.info(
            "BM25 index ready",
            documents=len(chunks),
        )

    # ------------------------------------------------------------------ #
    # Search
    # ------------------------------------------------------------------ #

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[tuple[DocumentChunk, float]]:
        """
        Search the BM25 index.

        Returns
        -------
        list[(DocumentChunk, score)]
        """

        if self._bm25 is None:
            raise RuntimeError(
                "BM25 index has not been built."
            )

        tokens = self._tokenize(query)

        scores = self._bm25.get_scores(tokens)

        ranked = sorted(
            zip(self._chunks, scores, strict=True),
            key=lambda x: x[1],
            reverse=True,
        )

        logger.info(
            "BM25 search completed",
            query=query,
            results=min(top_k, len(ranked)),
        )

        return ranked[:top_k]

    # ------------------------------------------------------------------ #
    # Tokenization
    # ------------------------------------------------------------------ #

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        """
        Lightweight tokenizer.

        Lowercases and extracts alphanumeric tokens.
        """

        return re.findall(
            r"\b[a-zA-Z0-9_]+\b",
            text.lower(),
        )