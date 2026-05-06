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


def check_index_stats() -> dict:
    """
    Get Pinecone index statistics for debugging.
    Returns dimension, total vector count, and namespace info.
    """
    try:
        stats = index.describe_index_stats()
        # Extract primitive values — Pinecone returns protobuf-like objects
        return {
            "index_name": _index_name,
            "dimension": int(stats.dimension) if hasattr(stats, 'dimension') else stats.get("dimension", "unknown"),
            "total_vector_count": int(stats.total_vector_count) if hasattr(stats, 'total_vector_count') else stats.get("total_vector_count", 0),
            "namespaces": {k: {"vector_count": int(v.vector_count)} for k, v in stats.namespaces.items()} if hasattr(stats, 'namespaces') else {},
            "status": "connected",
        }
    except Exception as e:
        return {
            "index_name": _index_name,
            "status": "error",
            "error": str(e),
        }


def check_user_vectors(user_id: str, profile_id: str) -> dict:
    """
    Check if a specific user/profile has any vectors in Pinecone.
    Uses a dummy query to check for existence.
    """
    try:
        from services.embedding_service import EMBEDDING_DIMS
        # Create a zero vector to query with
        dummy_vector = [0.0] * EMBEDDING_DIMS
        results = index.query(
            vector=dummy_vector,
            top_k=10,
            filter={
                "user_id": {"$eq": user_id},
                "profile_id": {"$eq": profile_id}
            },
            include_metadata=True
        )
        matches = results.get("matches", [])
        return {
            "user_id": user_id,
            "profile_id": profile_id,
            "vector_count": len(matches),
            "vectors": [
                {
                    "id": m["id"],
                    "data_type": m.get("metadata", {}).get("data_type", "unknown"),
                    "text_preview": m.get("metadata", {}).get("text", "")[:100],
                }
                for m in matches
            ]
        }
    except Exception as e:
        return {
            "user_id": user_id,
            "profile_id": profile_id,
            "error": str(e),
        }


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
        print(f"[PINECONE] Upserting {len(upsert_data)} vectors (dim={len(upsert_data[0][1])}) for user={user_id[:8]}... profile={profile_id[:8]}... type={data_type}", flush=True)
        index.upsert(vectors=upsert_data)
        print(f"[PINECONE] ✅ Upsert complete: {vector_ids}", flush=True)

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
    print(f"[PINECONE] Querying with dim={len(query_embedding)}, user={user_id[:8]}..., profile={profile_id[:8]}..., top_k={top_k}", flush=True)

    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        filter={
            "user_id": {"$eq": user_id},
            "profile_id": {"$eq": profile_id}
        },
        include_metadata=True
    )

    matches = results.get("matches", [])
    print(f"[PINECONE] Raw matches returned: {len(matches)}", flush=True)

    return [
        {
            "id": match["id"],
            "score": match["score"],
            "text": match["metadata"].get("text", ""),
            "data_type": match["metadata"].get("data_type", ""),
            "timestamp": match["metadata"].get("timestamp", ""),
        }
        for match in matches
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
