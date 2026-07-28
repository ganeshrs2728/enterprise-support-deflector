"""
ChromaDB repository.

Responsible for persisting and retrieving document embeddings.
"""

from __future__ import annotations

from typing import Any

import chromadb
from chromadb.api.models.Collection import Collection

from app.core.config import settings
from app.core.logger import get_logger
from app.schemas.document_rag import (
    ChunkMetadata,
    DocumentChunk,
)

logger = get_logger(__name__)


class VectorRepository:
    """
    Repository responsible for ChromaDB operations.
    """

    def __init__(self) -> None:

        logger.info(
            "Initializing ChromaDB",
            persist_directory=str(settings.chroma_persist_dir),
        )

        self.client = chromadb.PersistentClient(
            path=str(settings.chroma_persist_dir)
        )

        self.collection: Collection = (
            self.client.get_or_create_collection(
                name=settings.chroma_collection_name,
                metadata={
                    "description": (
                        "Enterprise Customer Support Knowledge Base"
                    )
                },
            )
        )

        logger.info(
            "ChromaDB ready",
            collection=settings.chroma_collection_name,
        )

    # ------------------------------------------------------------------
    # Insert
    # ------------------------------------------------------------------

    def add_chunks(
        self,
        chunks: list[DocumentChunk],
        embeddings: Any,
    ) -> None:
        """
        Store chunks in ChromaDB.
        """

        ids = []
        documents = []
        metadatas = []
        vectors = []

        for chunk, embedding in zip(
            chunks,
            embeddings,
            strict=True,
        ):

            ids.append(chunk.chunk_id)

            documents.append(chunk.text)

            metadatas.append(
                chunk.metadata.model_dump()
            )

            vectors.append(
                embedding.tolist()
            )

        self.collection.add(
            ids=ids,
            documents=documents,
            embeddings=vectors,
            metadatas=metadatas,
        )

        logger.info(
            "Stored chunks",
            total=len(ids),
        )

    # ------------------------------------------------------------------
    # Search
    # ------------------------------------------------------------------

    def search(
        self,
        query_embedding: Any,
        top_k: int | None = None,
    ) -> list[tuple[DocumentChunk, float]]:
        """
        Perform vector similarity search.

        Returns
        -------
        list[(DocumentChunk, similarity_score)]
        """

        top_k = top_k or settings.top_k_vector

        results = self.collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=top_k,
            include=[
                "documents",
                "metadatas",
                "distances",
            ],
        )

        chunks: list[
            tuple[DocumentChunk, float]
        ] = []

        ids = results["ids"][0]
        docs = results["documents"][0]
        metas = results["metadatas"][0]
        distances = results["distances"][0]

        for chunk_id, text, metadata, distance in zip(
            ids,
            docs,
            metas,
            distances,
            strict=True,
        ):

            chunk = DocumentChunk(
                chunk_id=chunk_id,
                text=text,
                metadata=ChunkMetadata(
                    **metadata
                ),
            )

            similarity = 1.0 - float(distance)

            chunks.append(
                (
                    chunk,
                    similarity,
                )
            )

        logger.info(
            "Vector search completed",
            results=len(chunks),
        )

        return chunks

    # ------------------------------------------------------------------
    # Utility
    # ------------------------------------------------------------------

    def count(self) -> int:
        """
        Return number of stored vectors.
        """

        return self.collection.count()

    def reset(self) -> None:
        """
        Delete and recreate collection.
        """

        logger.warning(
            "Resetting collection",
            collection=settings.chroma_collection_name,
        )

        self.client.delete_collection(
            settings.chroma_collection_name
        )

        self.collection = (
            self.client.get_or_create_collection(
                name=settings.chroma_collection_name
            )
        )

    def peek(
        self,
        limit: int = 5,
    ) -> list[DocumentChunk]:
        """
        Return sample chunks.
        """

        response = self.collection.peek(limit)

        chunks: list[
            DocumentChunk
        ] = []

        ids = response["ids"]
        docs = response["documents"]
        metas = response["metadatas"]

        for chunk_id, text, metadata in zip(
            ids,
            docs,
            metas,
            strict=True,
        ):

            chunks.append(
                DocumentChunk(
                    chunk_id=chunk_id,
                    text=text,
                    metadata=ChunkMetadata(
                        **metadata
                    ),
                )
            )

        return chunks