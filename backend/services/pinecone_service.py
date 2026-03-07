"""
Pinecone vector database service.
Handles upsert, query, and delete operations with user_id + profile_id isolation.
"""
from pinecone import Pinecone
import os
import time

# Initialize Pinecone
_pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
_index_name = os.getenv("PINECONE_INDEX_NAME", "rammedicfriend")
index = _pc.Index(_index_name)


def generate_vector_id(user_id: str, profile_id: str, data_type: str) -> str:
    """Generate a deterministic vector ID for Pinecone."""
    timestamp = int(time.time())
    return f"{user_id}__{profile_id}__{data_type}__{timestamp}"


def upsert_vectors(
    vectors: list[list[float]],
    texts: list[str],
    user_id: str,
    profile_id: str,
    data_type: str,
    source_id: str = "",
    timestamp: str = ""
) -> list[str]:
    """
    Store embedding vectors in Pinecone with metadata.
    Returns list of vector IDs stored.
    """
    vector_ids = []
    upsert_data = []

    for i, (vector, text) in enumerate(zip(vectors, texts)):
        vec_id = generate_vector_id(user_id, profile_id, data_type) + f"__{i}"
        metadata = {
            "user_id": user_id,
            "profile_id": profile_id,
            "data_type": data_type,
            "timestamp": timestamp or time.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "text": text[:1000],  # Pinecone metadata size limit
            "source_id": source_id,
        }
        upsert_data.append((vec_id, vector, metadata))
        vector_ids.append(vec_id)

    if upsert_data:
        index.upsert(vectors=upsert_data)

    return vector_ids


def query_vectors(
    query_embedding: list[float],
    user_id: str,
    profile_id: str,
    top_k: int = 5
) -> list[dict]:
    """
    Query Pinecone for the most relevant health history chunks.
    ALWAYS filters by BOTH user_id AND profile_id — never deviate.
    """
    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        filter={
            "user_id": {"$eq": user_id},
            "profile_id": {"$eq": profile_id}
        },
        include_metadata=True
    )

    return [
        {
            "id": match["id"],
            "score": match["score"],
            "text": match["metadata"].get("text", ""),
            "data_type": match["metadata"].get("data_type", ""),
            "timestamp": match["metadata"].get("timestamp", ""),
        }
        for match in results.get("matches", [])
    ]


def delete_profile_vectors(user_id: str, profile_id: str):
    """
    Delete ALL vectors for a profile when it's removed.
    Critical for data privacy on profile deletion.
    """
    index.delete(
        filter={
            "user_id": {"$eq": user_id},
            "profile_id": {"$eq": profile_id}
        }
    )
