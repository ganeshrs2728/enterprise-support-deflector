"""
Reciprocal Rank Fusion (RRF).

Combines multiple ranked retrieval lists into a single ranking.

Reference:
Cormack, Clarke & Buettcher (SIGIR 2009)
"""

from __future__ import annotations

from collections import defaultdict
from typing import Dict

from app.core.config import settings
from app.schemas.document_rag import DocumentChunk


class ReciprocalRankFusion:
    """
    Implements Reciprocal Rank Fusion (RRF).

    RRF score:

        score += 1 / (k + rank)

    where

        k = constant (typically 60)
        rank starts at 1
    """

    def __init__(
        self,
        k: int | None = None,
    ) -> None:

        self.k = k or settings.rrf_k

    def fuse(
        self,
        vector_results: list[tuple[DocumentChunk, float]],
        bm25_results: list[tuple[DocumentChunk, float]],
        top_k: int | None = None,
    ) -> list[tuple[DocumentChunk, float]]:
        """
        Merge ranked lists using Reciprocal Rank Fusion.

        Parameters
        ----------
        vector_results
            Results returned by ChromaDB.

        bm25_results
            Results returned by BM25.

        top_k
            Number of results to return.

        Returns
        -------
        list[(DocumentChunk, fused_score)]
        """

        fused_scores: Dict[str, float] = defaultdict(float)

        chunks: Dict[str, DocumentChunk] = {}

        # ------------------------------------------------------------
        # Vector Results
        # ------------------------------------------------------------

        for rank, (chunk, _) in enumerate(
            vector_results,
            start=1,
        ):

            chunks[chunk.chunk_id] = chunk

            fused_scores[chunk.chunk_id] += (
                1 / (self.k + rank)
            )

        # ------------------------------------------------------------
        # BM25 Results
        # ------------------------------------------------------------

        for rank, (chunk, _) in enumerate(
            bm25_results,
            start=1,
        ):

            chunks[chunk.chunk_id] = chunk

            fused_scores[chunk.chunk_id] += (
                1 / (self.k + rank)
            )

        ranked = sorted(
            (
                (
                    chunks[chunk_id],
                    score,
                )
                for chunk_id, score in fused_scores.items()
            ),
            key=lambda item: item[1],
            reverse=True,
        )

        top_k = top_k or settings.top_k_final

        return ranked[:top_k]