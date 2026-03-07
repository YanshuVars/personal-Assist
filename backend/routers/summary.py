"""
Doctor Summary router — Generate PDF summaries for doctor visits.
"""
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from typing import Optional
from google import genai
from google.genai import types
import datetime
import os
import io

from services.firebase_service import db, get_user_id, bucket
from services.embedding_service import get_query_embedding
from services.pinecone_service import query_vectors
from services.prompt_builder import build_summary_prompt

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_CHAIN = ["gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash"]

router = APIRouter()


class SummaryRequest(BaseModel):
    profile_id: str
    current_complaint: Optional[str] = ""


@router.post("/generate")
async def generate_summary(request: SummaryRequest, authorization: str = Header(...)):
    """Generate a doctor summary from the last 30 days of health history."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Get user profile
    profile_ref = db.collection("family_profiles").document(request.profile_id)
    profile_doc = profile_ref.get()
    if not profile_doc.exists or profile_doc.to_dict().get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Profile not found")

    profile_data = profile_doc.to_dict()

    # Determine complaint from most recent chat if not provided
    complaint = request.current_complaint
    if not complaint:
        recent_msgs = (
            db.collection("chat_history")
            .where("profile_id", "==", request.profile_id)
            .where("role", "==", "user")
            .order_by("created_at", direction="DESCENDING")
            .limit(1)
            .stream()
        )
        for msg in recent_msgs:
            complaint = msg.to_dict().get("message_text", "General health review")

    # Retrieve last 30 days of health context from Pinecone
    query_text = f"Health summary for {profile_data.get('name', 'patient')}: {complaint}"
    query_embedding = get_query_embedding(query_text)
    health_contexts = query_vectors(
        query_embedding=query_embedding,
        user_id=user_id,
        profile_id=request.profile_id,
        top_k=15,  # More context for comprehensive summary
    )

    # Build summary prompt and generate with Gemini
    prompt = build_summary_prompt(profile_data, health_contexts, complaint)
    # Generate with Gemini — try models until one works
    summary_text = None
    for model_name in MODEL_CHAIN:
        try:
            response = _client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(temperature=0.5, max_output_tokens=1500),
            )
            summary_text = response.text
            if summary_text:
                break
        except Exception:
            continue
    if not summary_text:
        raise HTTPException(status_code=503, detail="AI service temporarily unavailable")

    # Determine recommended specialist from the summary
    specialist = "General Physician"
    specialist_keywords = {
        "cardiologist": ["heart", "cardiac", "chest pain", "blood pressure", "hypertension"],
        "neurologist": ["headache", "migraine", "dizziness", "numbness", "seizure"],
        "dermatologist": ["skin", "rash", "acne", "eczema"],
        "orthopedic": ["bone", "joint", "back pain", "fracture"],
        "ent": ["ear", "nose", "throat", "sinus"],
        "psychiatrist": ["anxiety", "depression", "mental health", "stress"],
        "endocrinologist": ["diabetes", "thyroid", "hormone"],
    }
    complaint_lower = (complaint + " " + summary_text).lower()
    for spec, keywords in specialist_keywords.items():
        if any(kw in complaint_lower for kw in keywords):
            specialist = spec.title()
            break

    # Save summary to Firestore
    summary_data = {
        "user_id": user_id,
        "profile_id": request.profile_id,
        "current_complaint": complaint,
        "summary_text": summary_text,
        "recommended_specialist": specialist,
        "history_days_covered": 30,
        "created_at": datetime.datetime.utcnow(),
    }
    _, summary_ref = db.collection("doctor_summaries").add(summary_data)

    return {
        "success": True,
        "summary_id": summary_ref.id,
        "summary_text": summary_text,
        "recommended_specialist": specialist,
        "history_days_covered": 30,
        "created_at": datetime.datetime.utcnow().isoformat(),
    }


@router.get("/{profile_id}/history")
async def get_summary_history(profile_id: str, authorization: str = Header(...)):
    """Get all past generated summaries for a profile."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    summaries = []
    docs = (
        db.collection("doctor_summaries")
        .where("user_id", "==", user_id)
        .where("profile_id", "==", profile_id)
        .order_by("created_at", direction="DESCENDING")
        .stream()
    )
    for doc in docs:
        data = doc.to_dict()
        data["id"] = doc.id
        if data.get("created_at"):
            data["created_at"] = data["created_at"].isoformat()
        summaries.append(data)

    return {"summaries": summaries}
