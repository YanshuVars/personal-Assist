"""
Ingestion router — Handles data ingestion into Pinecone vector store.
"""
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
import datetime

from services.firebase_service import db, get_user_id
from services.embedding_service import get_embedding
from services.pinecone_service import upsert_vectors
from services.chunking_service import chunk_text

router = APIRouter()


class IngestRequest(BaseModel):
    profile_id: str
    text: str
    data_type: str  # onboarding_profile | daily_log | conversation | lab_report | doctor_summary
    source_id: str = ""
    timestamp: str = ""


@router.post("")
async def ingest_data(request: IngestRequest, authorization: str = Header(...)):
    """
    Ingest health data into Pinecone.
    Handles chunking, embedding, and upsert with proper metadata.
    Retries once on failure, logs error on second failure.
    """
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Chunk the text
    chunks = chunk_text(request.text)

    # Attempt ingestion with one retry
    max_attempts = 2
    for attempt in range(max_attempts):
        try:
            embeddings = [get_embedding(chunk) for chunk in chunks]
            vector_ids = upsert_vectors(
                vectors=embeddings,
                texts=chunks,
                user_id=user_id,
                profile_id=request.profile_id,
                data_type=request.data_type,
                source_id=request.source_id,
                timestamp=request.timestamp or datetime.datetime.utcnow().isoformat(),
            )
            return {
                "success": True,
                "vectors_stored": len(vector_ids),
                "chunk_count": len(chunks),
                "pinecone_ids": vector_ids,
            }
        except Exception as e:
            if attempt < max_attempts - 1:
                continue  # Retry once

            # Log failure on second attempt
            error_ref = db.collection("error_logs").add({
                "user_id": user_id,
                "profile_id": request.profile_id,
                "error_type": "ingestion_failure",
                "error_message": str(e),
                "payload": {"text": request.text[:500], "data_type": request.data_type},
                "retry_attempted": True,
                "resolved": False,
                "created_at": datetime.datetime.utcnow(),
            })

            raise HTTPException(status_code=500, detail={
                "error": "ingestion_failed",
                "message": "Ingestion failed after retry. Data logged for manual review.",
                "error_log_id": error_ref[1].id,
            })
