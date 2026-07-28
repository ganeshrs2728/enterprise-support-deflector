"""
Hybrid Retrieval Engine.

Combines:
1. Dense Vector Search (ChromaDB)
2. BM25 Keyword Search
3. Reciprocal Rank Fusion (RRF)
"""

from __future__ import annotations

from app.core.config import settings
from app.core.logger import get_logger
from app.rag.bm25 import BM25Retriever
from app.rag.embedding import EmbeddingService
from app.rag.rrf import ReciprocalRankFusion
from app.rag.vectordb import VectorRepository
from app.schemas.document_rag import DocumentChunk

logger = get_logger(__name__)


class HybridRetriever:
    """
    Hybrid document retriever.

    Retrieval pipeline:

        Query
          │
          ▼
    Query Embedding
          │
          ▼
    ┌───────────────┬────────────────┐
    │               │
    ▼               ▼
    Vector Search   BM25 Search
          │               │
          └──────┬────────┘
                 ▼
        Reciprocal Rank Fusion
                 ▼
       Ranked (Chunk, Score)
    """

    def __init__(
        self,
        vector_repository: VectorRepository,
        embedding_service: EmbeddingService,
        bm25_retriever: BM25Retriever,
    ) -> None:

        self.vector_repository = vector_repository
        self.embedding_service = embedding_service
        self.bm25_retriever = bm25_retriever

        # Create once and reuse
        self.rrf = ReciprocalRankFusion()

        logger.info("HybridRetriever initialized")

    def retrieve(
        self,
        query: str,
        top_k: int | None = None,
    ) -> list[tuple[DocumentChunk, float]]:
        """
        Retrieve relevant chunks using hybrid search.
        """

        top_k = top_k or settings.top_k_final

        logger.info(
            "Starting hybrid retrieval",
            query=query,
            top_k=top_k,
        )

        # ---------------------------------------------------------
        # Embed query
        # ---------------------------------------------------------

        query_embedding = self.embedding_service.embed_query(query)

        # ---------------------------------------------------------
        # Dense Retrieval
        # ---------------------------------------------------------

        vector_results = self.vector_repository.search(
            query_embedding=query_embedding,
            top_k=settings.top_k_vector,
        )

        logger.debug(
            "Vector search completed",
            results=len(vector_results),
        )

        # ---------------------------------------------------------
        # Sparse Retrieval
        # ---------------------------------------------------------

        bm25_results = self.bm25_retriever.search(
            query=query,
            top_k=settings.top_k_bm25,
        )

        logger.debug(
            "BM25 search completed",
            results=len(bm25_results),
        )

        # ---------------------------------------------------------
        # Reciprocal Rank Fusion
        # ---------------------------------------------------------

        fused_results = self.rrf.fuse(
            vector_results=vector_results,
            bm25_results=bm25_results,
            top_k=top_k,
        )

        logger.info(
            "Hybrid retrieval completed",
            vector_hits=len(vector_results),
            bm25_hits=len(bm25_results),
            final_results=len(fused_results),
        )

        return fused_results