from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Import routers
from routers import chat, ingest, summary, doctors, reports, profiles, logs

app = FastAPI(
    title="MedicFriend API",
    description="AI-Powered Personal Health Companion Backend",
    version="1.0.0"
)

# CORS — allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all for development; restrict in production
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Register routers
app.include_router(profiles.router, prefix="/api/profiles", tags=["Profiles"])
app.include_router(logs.router, prefix="/api/logs", tags=["Health Logs"])
app.include_router(chat.router, prefix="/api/chat", tags=["Chat"])
app.include_router(ingest.router, prefix="/api/ingest", tags=["Ingestion"])
app.include_router(summary.router, prefix="/api/summary", tags=["Doctor Summary"])
app.include_router(doctors.router, prefix="/api/doctors", tags=["Doctor Finder"])
app.include_router(reports.router, prefix="/api/reports", tags=["Lab Reports"])


@app.get("/")
async def root():
    return {"status": "ok", "message": "MedicFriend API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# ── Debug endpoints (dev only) ─────────────────────────────

@app.get("/api/debug/pinecone-status")
async def pinecone_status():
    """Check Pinecone index connectivity, dimensions, and vector count."""
    from services.pinecone_service import check_index_stats
    from services.embedding_service import EMBEDDING_DIMS
    stats = check_index_stats()
    stats["expected_embedding_dims"] = EMBEDDING_DIMS
    if stats.get("dimension") and stats["dimension"] != EMBEDDING_DIMS:
        stats["WARNING"] = f"DIMENSION MISMATCH! Index uses {stats['dimension']} but code embeds at {EMBEDDING_DIMS}. All upserts/queries will silently fail."
    return stats


@app.get("/api/debug/user-vectors/{profile_id}")
async def user_vectors(profile_id: str, authorization: str = Header(...)):
    """Check what vectors exist in Pinecone for a specific user/profile."""
    from services.firebase_service import get_user_id
    from services.pinecone_service import check_user_vectors
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    return check_user_vectors(user_id, profile_id)


@app.post("/api/profiles/reingest/{profile_id}")
async def reingest_profile(profile_id: str, authorization: str = Header(...)):
    """Re-trigger ingestion of a profile into Pinecone (for fixing missing vectors)."""
    from services.firebase_service import db, get_user_id
    from services.embedding_service import get_embedding
    from services.pinecone_service import upsert_vectors
    from services.chunking_service import format_profile_text, chunk_text
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")

    # Get profile data
    profile_ref = db.collection("family_profiles").document(profile_id)
    profile_doc = profile_ref.get()
    if not profile_doc.exists or profile_doc.to_dict().get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Profile not found")

    profile_data = profile_doc.to_dict()
    print(f"[REINGEST] Starting re-ingestion for profile {profile_id}", flush=True)
    print(f"[REINGEST] Profile data: {profile_data}", flush=True)

    # Format and ingest
    profile_text = format_profile_text(profile_data)
    print(f"[REINGEST] Formatted text: {profile_text}", flush=True)

    chunks = chunk_text(profile_text)
    print(f"[REINGEST] Chunks: {len(chunks)}", flush=True)

    embeddings = [get_embedding(chunk) for chunk in chunks]
    print(f"[REINGEST] Embeddings generated: {len(embeddings)}, dims: {len(embeddings[0]) if embeddings else 0}", flush=True)

    vector_ids = upsert_vectors(
        vectors=embeddings,
        texts=chunks,
        user_id=user_id,
        profile_id=profile_id,
        data_type="onboarding_profile",
        source_id=profile_id,
    )

    return {
        "success": True,
        "vectors_stored": len(vector_ids),
        "vector_ids": vector_ids,
        "profile_text": profile_text,
        "chunk_count": len(chunks),
    }
