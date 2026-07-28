# """Embedding utilities."""

# from functools import lru_cache

# from sentence_transformers import SentenceTransformer

# from app.core.config import get_settings


# @lru_cache(maxsize=1)
# def get_embedding_model() -> SentenceTransformer:
#     """Load and cache the sentence-transformer model."""
#     settings = get_settings()
#     return SentenceTransformer(settings.embedding_model_name)


# def embed_texts(texts: list[str]) -> list[list[float]]:
#     """Embed a list of texts as normalized vectors."""
#     model = get_embedding_model()
#     embeddings = model.encode(texts, normalize_embeddings=True)
#     return embeddings.tolist()


# def embed_query(text: str) -> list[float]:
#     """Embed one query string."""
#     return embed_texts([text])[0]
