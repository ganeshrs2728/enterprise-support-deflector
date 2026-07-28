"""
Semantic Markdown chunker.

Splits Markdown documentation into semantic chunks using headings while
preserving document hierarchy and metadata.
"""

from __future__ import annotations

import re
import uuid

from app.core.config import settings
from app.core.logger import get_logger
from app.schemas.document_rag import (
    ChunkMetadata,
    Document,
    DocumentChunk,
)

logger = get_logger(__name__)


HEADING_PATTERN = re.compile(r"^(#{1,6})\s+(.*)$")


class MarkdownChunker:
    """
    Semantic Markdown chunker.

    Splits documents by headings and further chunks oversized sections
    while preserving metadata.
    """

    def __init__(
        self,
        chunk_size: int | None = None,
        chunk_overlap: int | None = None,
    ) -> None:

        self.chunk_size = chunk_size or settings.chunk_size
        self.chunk_overlap = chunk_overlap or settings.chunk_overlap

    def chunk_documents(
        self,
        documents: list[Document],
    ) -> list[DocumentChunk]:
        """
        Chunk every document.

        Parameters
        ----------
        documents
            Loaded markdown documents.

        Returns
        -------
        list[DocumentChunk]
        """

        chunks: list[DocumentChunk] = []

        for document in documents:
            chunks.extend(
                self.chunk_document(document)
            )

        logger.info(
            "Chunking completed",
            documents=len(documents),
            chunks=len(chunks),
        )

        return chunks

    def chunk_document(
        self,
        document: Document,
    ) -> list[DocumentChunk]:
        """
        Chunk one markdown document.
        """

        sections = self._split_into_sections(document.content)

        chunks: list[DocumentChunk] = []

        chunk_index = 0

        for section_title, section_text in sections:

            for chunk_text in self._chunk_text(section_text):

                metadata = ChunkMetadata(
                    document_id=document.document_id,
                    filename=document.filename,
                    title=document.title,
                    section=section_title,
                    source=f"{document.filename}#{self._slug(section_title)}",
                    chunk_index=chunk_index,
                    token_count=self._estimate_tokens(chunk_text),
                )

                chunks.append(
                    DocumentChunk(
                        chunk_id=str(uuid.uuid4()),
                        text=chunk_text,
                        metadata=metadata,
                    )
                )

                chunk_index += 1

        logger.info(
            "Document chunked",
            document=document.filename,
            chunks=len(chunks),
        )

        return chunks

    def _split_into_sections(
        self,
        markdown: str,
    ) -> list[tuple[str, str]]:
        """
        Split markdown using headings.
        """

        sections: list[tuple[str, str]] = []

        current_heading = "Introduction"

        buffer: list[str] = []

        for line in markdown.splitlines():

            match = HEADING_PATTERN.match(line)

            if match:

                if buffer:

                    sections.append(
                        (
                            current_heading,
                            "\n".join(buffer).strip(),
                        )
                    )

                current_heading = match.group(2).strip()

                buffer = []

                continue

            buffer.append(line)

        if buffer:

            sections.append(
                (
                    current_heading,
                    "\n".join(buffer).strip(),
                )
            )

        return sections

    def _chunk_text(
        self,
        text: str,
    ) -> list[str]:
        """
        Split large sections into overlapping chunks.
        """

        paragraphs = text.split("\n\n")

        chunks: list[str] = []

        current = ""

        for paragraph in paragraphs:

            candidate = (
                current
                + "\n\n"
                + paragraph
                if current
                else paragraph
            )

            if (
                self._estimate_tokens(candidate)
                <= self.chunk_size
            ):

                current = candidate

            else:

                if current:
                    chunks.append(current)

                current = paragraph

        if current:

            chunks.append(current)

        return chunks

    @staticmethod
    def _estimate_tokens(
        text: str,
    ) -> int:
        """
        Approximate token count.

        A good approximation for English text is:

        1 token ≈ 4 characters.
        """

        return max(
            1,
            len(text) // 4,
        )

    @staticmethod
    def _slug(
        heading: str,
    ) -> str:
        """
        Convert heading into URL-friendly slug.
        """

        slug = heading.lower()

        slug = re.sub(
            r"[^a-z0-9]+",
            "-",
            slug,
        )

        return slug.strip("-")