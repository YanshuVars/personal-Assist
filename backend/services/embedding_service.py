"""
Embedding service using Google Gemini gemini-embedding-001.
Converts text into 768-dimensional vectors for Pinecone storage and search.
"""
from google import genai
import os

# Initialize Gemini client
_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

EMBEDDING_MODEL = "gemini-embedding-001"
EMBEDDING_DIMS = 768  # Must match Pinecone index dimension


def get_embedding(text: str) -> list[float]:
    """
    Generate a 768-dimension embedding for a single text string.
    Uses Gemini gemini-embedding-001 model with output_dimensionality=768.
    """
    result = _client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config={"output_dimensionality": EMBEDDING_DIMS},
    )
    return result.embeddings[0].values


def get_query_embedding(text: str) -> list[float]:
    """
    Generate an embedding optimized for search queries.
    """
    result = _client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config={"output_dimensionality": EMBEDDING_DIMS},
    )
    return result.embeddings[0].values


def get_embeddings_batch(texts: list[str]) -> list[list[float]]:
    """
    Generate embeddings for multiple texts in one call.
    More efficient for ingesting multiple chunks.
    """
    result = _client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=texts,
        config={"output_dimensionality": EMBEDDING_DIMS},
    )
    return [e.values for e in result.embeddings]
