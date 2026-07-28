"""
Document loader.

Responsible for loading Markdown documents from disk and converting them
into Document domain objects.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from app.core.config import settings
from app.core.logger import get_logger
from app.schemas.document_rag import Document

logger = get_logger(__name__)


class DocumentLoader:
    """
    Loads Markdown documentation from disk.
    """

    def __init__(self, documents_dir: Path | None = None) -> None:
        self.documents_dir = documents_dir or settings.documents_dir

    def load_documents(self) -> list[Document]:
        """
        Load every Markdown document from the configured directory.

        Returns
        -------
        list[Document]
            Loaded documents.

        Raises
        ------
        FileNotFoundError
            If the documentation directory does not exist.
        """

        if not self.documents_dir.exists():
            raise FileNotFoundError(
                f"Documentation directory not found: {self.documents_dir}"
            )

        markdown_files = sorted(
            self.documents_dir.glob("*.md")
        )

        logger.info(
            "Loading markdown documents",
            directory=str(self.documents_dir),
            total_files=len(markdown_files),
        )

        documents: list[Document] = []

        for file_path in markdown_files:
            document = self._load_document(file_path)

            documents.append(document)

        logger.info(
            "Documents loaded successfully",
            total_documents=len(documents),
        )

        return documents

    def _load_document(self, file_path: Path) -> Document:
        """
        Load a single Markdown document.

        Parameters
        ----------
        file_path
            Markdown file.

        Returns
        -------
        Document
        """

        logger.debug(
            "Reading markdown file",
            file=file_path.name,
        )

        content = file_path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:
            logger.warning(
                "Skipping empty document",
                file=file_path.name,
            )

        title = self._extract_title(content)

        document_id = self._generate_document_id(
            file_path.name
        )

        return Document(
            document_id=document_id,
            filename=file_path.name,
            path=file_path.resolve(),
            title=title,
            content=content,
        )

    @staticmethod
    def _extract_title(content: str) -> str:
        """
        Extract document title.

        Uses the first Markdown H1 heading.

        Falls back to "Untitled Document".
        """

        for line in content.splitlines():

            line = line.strip()

            if line.startswith("# "):
                return line.replace("# ", "").strip()

        return "Untitled Document"

    @staticmethod
    def _generate_document_id(filename: str) -> str:
        """
        Generate a deterministic document id.

        The same filename always produces
        the same document identifier.
        """

        return hashlib.sha256(
            filename.encode("utf-8")
        ).hexdigest()[:16]