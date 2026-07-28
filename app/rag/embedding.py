"""
Embedding service.

Generates dense vector embeddings for documents and queries using
Sentence Transformers.
"""

from __future__ import annotations

import time

import numpy as np
from sentence_transformers import SentenceTransformer

from app.core.config import settings
from app.core.logger import get_logger
from app.schemas.document_rag import DocumentChunk

logger = get_logger(__name__)


class EmbeddingService:
    """
    Generates embeddings for document chunks and user queries.
    """

    _model: SentenceTransformer | None = None

    def __init__(self) -> None:
        """
        Initialise the embedding service.
        """

        if EmbeddingService._model is None:

            logger.info(
                "Loading embedding model",
                model=settings.embedding_model_name,
            )

            start = time.perf_counter()

            EmbeddingService._model = SentenceTransformer(
                settings.embedding_model_name
            )

            elapsed = time.perf_counter() - start

            logger.info(
                "Embedding model loaded",
                elapsed_seconds=round(elapsed, 2),
            )

        self.model = EmbeddingService._model

    # ------------------------------------------------------------------ #
    # Document Embeddings
    # ------------------------------------------------------------------ #

    def embed_chunks(
        self,
        chunks: list[DocumentChunk],
    ) -> np.ndarray:
        """
        Generate embeddings for document chunks.

        Parameters
        ----------
        chunks
            Document chunks.

        Returns
        -------
        numpy.ndarray
            Shape:
                (num_chunks, embedding_dimension)
        """

        texts = [
            chunk.text
            for chunk in chunks
        ]

        logger.info(
            "Generating chunk embeddings",
            chunks=len(texts),
        )

        start = time.perf_counter()

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=True,
            show_progress_bar=True,
        )

        elapsed = time.perf_counter() - start

        logger.info(
            "Chunk embeddings generated",
            chunks=len(texts),
            elapsed_seconds=round(elapsed, 2),
        )

        return embeddings

    # ------------------------------------------------------------------ #
    # Query Embedding
    # ------------------------------------------------------------------ #

    def embed_query(
        self,
        query: str,
    ) -> np.ndarray:
        """
        Generate an embedding for a single user query.
        """

        embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )

        return embedding

    # ------------------------------------------------------------------ #
    # Utility
    # ------------------------------------------------------------------ #

    @property
    def embedding_dimension(self) -> int:
        """
        Return embedding dimension.
        """

        return self.model.get_sentence_embedding_dimension()