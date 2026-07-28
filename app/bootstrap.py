"""
Application bootstrap.

Initializes application-wide resources during startup.

Responsibilities
----------------
- Load documentation
- Chunk documents
- Build BM25 index
"""

from __future__ import annotations

from app.core.logger import get_logger
from app.rag.bm25 import BM25Retriever
from app.rag.chunker import MarkdownChunker
from app.rag.loader import DocumentLoader

logger = get_logger(__name__)

# ----------------------------------------------------------------------
# Singleton resources
# ----------------------------------------------------------------------

_bm25_retriever: BM25Retriever | None = None


def initialize_application() -> None:
    """
    Initialize application resources.

    This function should be called once during FastAPI startup.
    """

    global _bm25_retriever

    logger.info("Initializing application resources")

    # ----------------------------------------------------------
    # Load documentation
    # ----------------------------------------------------------

    loader = DocumentLoader()

    documents = loader.load_documents()

    logger.info(
        "Documents loaded",
        count=len(documents),
    )

    # ----------------------------------------------------------
    # Chunk documents
    # ----------------------------------------------------------

    chunker = MarkdownChunker()

    chunks = chunker.chunk_documents(documents)

    logger.info(
        "Documents chunked",
        chunks=len(chunks),
    )

    # ----------------------------------------------------------
    # Build BM25 index
    # ----------------------------------------------------------

    bm25 = BM25Retriever()

    bm25.build_index(chunks)

    _bm25_retriever = bm25

    logger.info(
        "Application bootstrap completed",
        chunks=len(chunks),
    )


def get_bm25_retriever() -> BM25Retriever:
    """
    Return initialized BM25 retriever.
    """

    if _bm25_retriever is None:
        raise RuntimeError(
            "Application has not been initialized. "
            "Call initialize_application() first."
        )

    return _bm25_retriever