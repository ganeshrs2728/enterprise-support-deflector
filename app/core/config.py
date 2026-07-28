"""
Application configuration.

All runtime configuration is loaded from environment variables using
pydantic-settings.

Configuration is cached to avoid repeatedly reading environment variables.
"""

from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application runtime settings."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # -------------------------------------------------------------------------
    # Application
    # -------------------------------------------------------------------------

    app_name: str = Field(
        default="enterprise-support-deflector",
        alias="APP_NAME",
    )

    app_version: str = Field(
        default="1.0.0",
        alias="APP_VERSION",
    )

    app_env: Literal["development", "staging", "production"] = Field(
        default="development",
        alias="APP_ENV",
    )

    debug: bool = Field(
        default=False,
        alias="DEBUG",
    )

    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO",
        alias="LOG_LEVEL",
    )

    # -------------------------------------------------------------------------
    # Documents
    # -------------------------------------------------------------------------

    documents_dir: Path = Field(
        default=Path("./data/docs"),
        alias="DOCUMENTS_DIR",
    )

    # -------------------------------------------------------------------------
    # ChromaDB
    # -------------------------------------------------------------------------

    chroma_persist_dir: Path = Field(
        default=Path("./chroma_db"),
        alias="CHROMA_PERSIST_DIR",
    )

    chroma_collection_name: str = Field(
        default="support_docs",
        alias="CHROMA_COLLECTION_NAME",
    )

    # -------------------------------------------------------------------------
    # Embeddings
    # -------------------------------------------------------------------------

    embedding_provider: Literal[
        "sentence_transformers",
        "openai",
        "ollama",
    ] = Field(
        default="sentence_transformers",
        alias="EMBEDDING_PROVIDER",
    )

    embedding_model_name: str = Field(
        default="BAAI/bge-small-en-v1.5",
        alias="EMBEDDING_MODEL_NAME",
    )

    # -------------------------------------------------------------------------
    # Chunking
    # -------------------------------------------------------------------------

    chunk_size: int = Field(
        default=700,
        ge=100,
        le=2000,
        alias="CHUNK_SIZE",
    )

    chunk_overlap: int = Field(
        default=100,
        ge=0,
        le=500,
        alias="CHUNK_OVERLAP",
    )

    # -------------------------------------------------------------------------
    # Retrieval
    # -------------------------------------------------------------------------

    top_k_vector: int = Field(
        default=6,
        ge=1,
        le=20,
        alias="TOP_K_VECTOR",
    )

    top_k_bm25: int = Field(
        default=6,
        ge=1,
        le=20,
        alias="TOP_K_BM25",
    )

    top_k_final: int = Field(
        default=6,
        ge=1,
        le=20,
        alias="TOP_K_FINAL",
    )

    rrf_k: int = Field(
        default=60,
        ge=1,
        alias="RRF_K",
    )

    # -------------------------------------------------------------------------
    # LLM Provider
    # -------------------------------------------------------------------------

    llm_provider: Literal[
        "ollama",
        "openai",
        "anthropic",
    ] = Field(
        default="ollama",
        alias="LLM_PROVIDER",
    )

    # -------------------------------------------------------------------------
    # Ollama
    # -------------------------------------------------------------------------

    ollama_model: str = Field(
        default="llama3.1:8b",
        alias="OLLAMA_MODEL",
    )

    ollama_base_url: str = Field(
        default="http://localhost:11434",
        alias="OLLAMA_BASE_URL",
    )

    # -------------------------------------------------------------------------
    # OpenAI
    # -------------------------------------------------------------------------

    openai_model: str = Field(
        default="gpt-4o-mini",
        alias="OPENAI_MODEL",
    )

    openai_api_key: str | None = Field(
        default=None,
        alias="OPENAI_API_KEY",
    )

    # -------------------------------------------------------------------------
    # Anthropic
    # -------------------------------------------------------------------------

    anthropic_model: str = Field(
        default="claude-3-5-haiku-latest",
        alias="ANTHROPIC_MODEL",
    )

    anthropic_api_key: str | None = Field(
        default=None,
        alias="ANTHROPIC_API_KEY",
    )

    # -------------------------------------------------------------------------
    # API Server
    # -------------------------------------------------------------------------

    host: str = Field(
        default="0.0.0.0",
        alias="HOST",
    )

    port: int = Field(
        default=8000,
        ge=1,
        le=65535,
        alias="PORT",
    )

    # -------------------------------------------------------------------------
    # Guardrails
    # -------------------------------------------------------------------------

    max_query_length: int = Field(
        default=4000,
        ge=100,
        alias="MAX_QUERY_LENGTH",
    )

    enable_pii_detection: bool = Field(
        default=True,
        alias="ENABLE_PII_DETECTION",
    )

    enable_prompt_injection_check: bool = Field(
        default=True,
        alias="ENABLE_PROMPT_INJECTION_CHECK",
    )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """
    Return a cached Settings instance.

    This ensures environment variables are read only once during the
    application lifecycle.
    """
    return Settings()


# Singleton settings object used throughout the application.
settings = get_settings()