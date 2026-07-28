"""Persistent vector and sparse retrieval store."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from math import exp
from pathlib import Path

import chromadb
import structlog
from chromadb.api.models.Collection import Collection
from rank_bm25 import BM25Okapi

from app.core.config import get_settings
from app.rag.chunking import Chunk
from app.rag.embeddings import embed_query, embed_texts

logger = structlog.get_logger(__name__)


@dataclass(slots=True)
class RetrievedChunk:
    """Retrieved chunk with retrieval metadata."""

    chunk_id: str
    source: str
    heading: str
    text: str
    vector_distance: float | None = None
    vector_score: float | None = None
    bm25_score: float | None = None
    fused_score: float | None = None


class RetrievalStore:
    """Hybrid retrieval store backed by Chroma and BM25."""

    def __init__(self) -> None:
        self._settings = get_settings()
        self._settings.chroma_persist_dir.mkdir(parents=True, exist_ok=True)
        self._client = chromadb.PersistentClient(path=str(self._settings.chroma_persist_dir))
        self._collection = self._client.get_or_create_collection(
            name=self._settings.chroma_collection_name,
            metadata={"hnsw:space": "cosine"},
        )
        self._bm25: BM25Okapi | None = None
        self._bm25_ids: list[str] = []
        self._chunk_map: dict[str, RetrievedChunk] = {}
        self._refresh_sparse_index()

    @property
    def collection(self) -> Collection:
        """Expose Chroma collection."""
        return self._collection

    def ingest(self, chunks: list[Chunk]) -> None:
        """Insert or update chunks in the retrieval store."""
        if not chunks:
            return

        embeddings = embed_texts([chunk.text for chunk in chunks])
        self._collection.upsert(
            ids=[chunk.chunk_id for chunk in chunks],
            embeddings=embeddings,
            documents=[chunk.text for chunk in chunks],
            metadatas=[
                {"source": chunk.source, "heading": chunk.heading, "chunk_id": chunk.chunk_id}
                for chunk in chunks
            ],
        )
        self._refresh_sparse_index()
        logger.info("documents_ingested", chunk_count=len(chunks))

    def retrieve(self, query: str) -> list[RetrievedChunk]:
        """Run hybrid retrieval and reciprocal rank fusion."""
        vector_hits = self._vector_search(query)
        bm25_hits = self._bm25_search(query)
        fused = self._rrf_fuse(vector_hits, bm25_hits)
        return fused[: self._settings.top_k_final]

    def document_count(self) -> int:
        """Return number of indexed chunks."""
        return self._collection.count()

    def _refresh_sparse_index(self) -> None:
        fetched = self._collection.get(include=["documents", "metadatas"])
        ids = fetched.get("ids", [])
        docs = fetched.get("documents", [])
        metadatas = fetched.get("metadatas", [])

        self._bm25_ids = list(ids)
        self._chunk_map = {}
        tokenized_corpus: list[list[str]] = []

        for chunk_id, text, metadata in zip(ids, docs, metadatas, strict=False):
            source = metadata["source"]
            heading = metadata["heading"]
            retrieved = RetrievedChunk(
                chunk_id=chunk_id,
                source=source,
                heading=heading,
                text=text,
            )
            self._chunk_map[chunk_id] = retrieved
            tokenized_corpus.append(_tokenize(text))

        self._bm25 = BM25Okapi(tokenized_corpus) if tokenized_corpus else None

    def _vector_search(self, query: str) -> list[RetrievedChunk]:
        if self.document_count() == 0:
            return []
        result = self._collection.query(
            query_embeddings=[embed_query(query)],
            n_results=self._settings.top_k_vector,
            include=["documents", "metadatas", "distances"],
        )
        ids = result["ids"][0]
        docs = result["documents"][0]
        metadatas = result["metadatas"][0]
        distances = result["distances"][0]
        hits: list[RetrievedChunk] = []
        for chunk_id, text, metadata, distance in zip(ids, docs, metadatas, distances, strict=False):
            score = max(0.0, 1.0 - float(distance))
            hits.append(
                RetrievedChunk(
                    chunk_id=chunk_id,
                    source=metadata["source"],
                    heading=metadata["heading"],
                    text=text,
                    vector_distance=float(distance),
                    vector_score=score,
                )
            )
        return hits

    def _bm25_search(self, query: str) -> list[RetrievedChunk]:
        if self._bm25 is None:
            return []
        query_tokens = _tokenize(query)
        scores = self._bm25.get_scores(query_tokens)
        ranked = sorted(enumerate(scores), key=lambda item: item[1], reverse=True)
        hits: list[RetrievedChunk] = []
        for corpus_index, score in ranked[: self._settings.top_k_bm25]:
            chunk_id = self._bm25_ids[corpus_index]
            base = self._chunk_map[chunk_id]
            hits.append(
                RetrievedChunk(
                    chunk_id=base.chunk_id,
                    source=base.source,
                    heading=base.heading,
                    text=base.text,
                    bm25_score=float(score),
                )
            )
        return hits

    def _rrf_fuse(
        self, vector_hits: list[RetrievedChunk], bm25_hits: list[RetrievedChunk]
    ) -> list[RetrievedChunk]:
        fused: dict[str, RetrievedChunk] = {}
        scores: dict[str, float] = {}

        for rank, hit in enumerate(vector_hits, start=1):
            fused.setdefault(hit.chunk_id, hit)
            scores[hit.chunk_id] = scores.get(hit.chunk_id, 0.0) + (
                1.0 / (self._settings.rrf_k + rank)
            )

        for rank, hit in enumerate(bm25_hits, start=1):
            existing = fused.get(hit.chunk_id)
            if existing is None:
                fused[hit.chunk_id] = hit
            else:
                existing.bm25_score = hit.bm25_score
            scores[hit.chunk_id] = scores.get(hit.chunk_id, 0.0) + (
                1.0 / (self._settings.rrf_k + rank)
            )

        for chunk_id, score in scores.items():
            fused[chunk_id].fused_score = score
            if fused[chunk_id].vector_distance is not None and fused[chunk_id].vector_score is None:
                fused[chunk_id].vector_score = max(0.0, 1.0 - fused[chunk_id].vector_distance)

        return sorted(fused.values(), key=lambda item: item.fused_score or 0.0, reverse=True)


def _tokenize(text: str) -> list[str]:
    return [token for token in text.lower().split() if token]
