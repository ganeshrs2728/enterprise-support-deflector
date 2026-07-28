

from __future__ import annotations

import sys
from pathlib import Path

# ---------------------------------------------------------------------
# Allow running directly:
# python scripts/ingest.py
# ---------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# ---------------------------------------------------------------------

from app.core.logger import get_logger
from app.rag.chunker import MarkdownChunker
from app.rag.embedding import EmbeddingService
from app.rag.loader import DocumentLoader
from app.rag.vectordb import VectorRepository

logger = get_logger(__name__)


def ingest() -> None:
    """
    Execute the complete ingestion pipeline.
    """

    logger.info("=" * 80)
    logger.info("Starting knowledge base ingestion")
    logger.info("=" * 80)

    # ------------------------------------------------------------
    # Load Documents
    # ------------------------------------------------------------

    loader = DocumentLoader()

    documents = loader.load_documents()

    logger.info(
        "Documents loaded",
        total_documents=len(documents),
    )

    # ------------------------------------------------------------
    # Chunk Documents
    # ------------------------------------------------------------

    chunker = MarkdownChunker()

    chunks = chunker.chunk_documents(documents)

    logger.info(
        "Chunking completed",
        total_chunks=len(chunks),
    )

    # ------------------------------------------------------------
    # Generate Embeddings
    # ------------------------------------------------------------

    embedding_service = EmbeddingService()

    embeddings = embedding_service.embed_chunks(chunks)

    logger.info(
        "Embeddings generated",
        vectors=len(embeddings),
    )

    # ------------------------------------------------------------
    # Store into ChromaDB
    # ------------------------------------------------------------

    repository = VectorRepository()

    existing_vectors = repository.count()

    if existing_vectors > 0:

        logger.warning(
            "Existing vectors detected",
            total=existing_vectors,
        )

        logger.info("Resetting Chroma collection")

        repository.reset()

    repository.add_chunks(
        chunks=chunks,
        embeddings=embeddings,
    )

    logger.info(
        "Knowledge base created successfully",
        documents=len(documents),
        chunks=len(chunks),
        vectors=repository.count(),
    )

    logger.info("=" * 80)
    logger.info("Ingestion completed successfully")
    logger.info("=" * 80)


def main() -> None:
    """
    Entry point.
    """

    try:

        ingest()

    except KeyboardInterrupt:

        logger.warning("Ingestion cancelled")

    except Exception as exc:

        logger.exception(
            "Ingestion failed",
            error=str(exc),
        )

        raise


if __name__ == "__main__":
    main()