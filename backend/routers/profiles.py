"""
Profiles router — Onboarding, CRUD operations for family profiles.
"""
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from typing import Optional
import datetime

from services.firebase_service import db, get_user_id
from services.embedding_service import get_embedding
from services.pinecone_service import upsert_vectors, delete_profile_vectors
from services.chunking_service import format_profile_text, chunk_text

router = APIRouter()


class OnboardingRequest(BaseModel):
    name: str
    age: Optional[int] = None
    gender: Optional[str] = None
    height_cm: Optional[float] = None
    weight_kg: Optional[float] = None
    city: Optional[str] = None
    conditions: Optional[list[str]] = []
    medications: Optional[str] = ""
    allergies: Optional[str] = ""
    family_history: Optional[list[str]] = []
    health_goals: Optional[list[str]] = []
    is_primary: Optional[bool] = False


class ProfileUpdateRequest(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    height_cm: Optional[float] = None
    weight_kg: Optional[float] = None
    city: Optional[str] = None
    conditions: Optional[list[str]] = None
    medications: Optional[str] = None
    allergies: Optional[str] = None
    family_history: Optional[list[str]] = None
    health_goals: Optional[list[str]] = None


@router.post("/onboarding")
async def create_profile(request: OnboardingRequest, authorization: str = Header(...)):
    """Create a health profile for onboarding or adding a family member."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Check max 5 profiles
    existing = db.collection("family_profiles").where("user_id", "==", user_id).stream()
    count = sum(1 for _ in existing)
    if count >= 5:
        raise HTTPException(status_code=400, detail={
            "error": "max_profiles_reached",
            "message": "Maximum of 5 profiles allowed per account"
        })

    # Create profile in Firestore
    profile_data = {
        "user_id": user_id,
        "name": request.name,
        "age": request.age,
        "gender": request.gender,
        "height_cm": request.height_cm,
        "weight_kg": request.weight_kg,
        "city": request.city,
        "conditions": request.conditions,
        "medications": request.medications,
        "allergies": request.allergies,
        "family_history": request.family_history,
        "health_goals": request.health_goals,
        "is_primary": request.is_primary,
        "onboarding_complete": True,
        "created_at": datetime.datetime.utcnow(),
        "updated_at": datetime.datetime.utcnow(),
    }

    # Add to Firestore
    _, profile_ref = db.collection("family_profiles").add(profile_data)
    profile_id = profile_ref.id

    # Ingest profile into Pinecone for RAG
    try:
        profile_text = format_profile_text(request.model_dump())
        print(f"[PROFILE INGEST] Formatted text: {profile_text[:200]}...", flush=True)
        chunks = chunk_text(profile_text)
        print(f"[PROFILE INGEST] Chunks: {len(chunks)}", flush=True)
        embeddings = [get_embedding(chunk) for chunk in chunks]
        print(f"[PROFILE INGEST] Embeddings: {len(embeddings)}, dims: {len(embeddings[0]) if embeddings else 0}", flush=True)
        upsert_vectors(
            vectors=embeddings,
            texts=chunks,
            user_id=user_id,
            profile_id=profile_id,
            data_type="onboarding_profile",
            source_id=profile_id,
        )
        print(f"[PROFILE INGEST] ✅ Profile ingested into Pinecone successfully", flush=True)
    except Exception as e:
        # Log error but don't fail — profile was saved
        print(f"[PROFILE INGEST] ❌ INGESTION FAILED: {e}", flush=True)
        import traceback
        traceback.print_exc()
        db.collection("error_logs").add({
            "user_id": user_id,
            "profile_id": profile_id,
            "error_type": "ingestion_failure",
            "error_message": str(e),
            "created_at": datetime.datetime.utcnow(),
        })

    return {
        "success": True,
        "profile_id": profile_id,
        "message": "Health profile created successfully",
        "onboarding_complete": True,
    }


@router.get("")
async def get_profiles(authorization: str = Header(...)):
    """Get all profiles for the authenticated user."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    profiles = []
    docs = db.collection("family_profiles").where("user_id", "==", user_id).stream()
    for doc in docs:
        data = doc.to_dict()
        data["id"] = doc.id
        # Serialize datetime fields to ISO strings for JSON compatibility
        for field in ["created_at", "updated_at"]:
            if data.get(field) and hasattr(data[field], "isoformat"):
                data[field] = data[field].isoformat()
        profiles.append(data)

    return {"profiles": profiles}


@router.put("/{profile_id}")
async def update_profile(profile_id: str, request: ProfileUpdateRequest, authorization: str = Header(...)):
    """Update an existing profile."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Verify profile belongs to user
    profile_ref = db.collection("family_profiles").document(profile_id)
    profile_doc = profile_ref.get()
    if not profile_doc.exists or profile_doc.to_dict().get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Profile not found")

    # Update only provided fields
    update_data = {k: v for k, v in request.model_dump().items() if v is not None}
    update_data["updated_at"] = datetime.datetime.utcnow()
    profile_ref.update(update_data)

    return {"success": True, "message": "Profile updated successfully"}


@router.delete("/{profile_id}")
async def delete_profile(profile_id: str, authorization: str = Header(...)):
    """Delete a family member profile and all associated data."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Verify profile belongs to user and is not primary
    profile_ref = db.collection("family_profiles").document(profile_id)
    profile_doc = profile_ref.get()
    if not profile_doc.exists or profile_doc.to_dict().get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Profile not found")

    if profile_doc.to_dict().get("is_primary"):
        raise HTTPException(status_code=403, detail={
            "error": "cannot_delete_primary",
            "message": "Your primary profile cannot be deleted"
        })

    # Delete all associated Pinecone vectors
    delete_profile_vectors(user_id, profile_id)

    # Delete associated Firestore collections
    for collection_name in ["health_logs", "chat_history", "doctor_summaries", "lab_reports"]:
        docs = db.collection(collection_name).where("profile_id", "==", profile_id).stream()
        for doc in docs:
            doc.reference.delete()

    # Delete profile itself
    profile_ref.delete()

    return {"success": True, "message": "Profile and all associated data permanently deleted"}
