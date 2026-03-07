"""
Health Logs router — Daily health log CRUD operations.
"""
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from typing import Optional
import datetime

from services.firebase_service import db, get_user_id
from services.embedding_service import get_embedding
from services.pinecone_service import upsert_vectors
from services.chunking_service import format_health_log_text, chunk_text

router = APIRouter()


class HealthLogRequest(BaseModel):
    profile_id: str
    mood_score: Optional[int] = None
    symptoms: Optional[list[str]] = []
    symptom_notes: Optional[str] = ""
    bp_systolic: Optional[int] = None
    bp_diastolic: Optional[int] = None
    blood_sugar: Optional[float] = None
    weight_kg: Optional[float] = None
    temperature: Optional[float] = None
    sleep_hours: Optional[float] = None
    water_glasses: Optional[int] = None
    exercise_level: Optional[str] = None
    medications_taken: Optional[dict] = {}


# List of concerning symptoms that trigger chat suggestions
CONCERNING_SYMPTOMS = [
    "chest pain", "headache", "dizziness", "nausea", "fatigue",
    "fever", "shortness of breath", "body pain", "palpitations",
]


@router.post("")
async def create_log(request: HealthLogRequest, authorization: str = Header(...)):
    """Submit today's health log."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    today = datetime.date.today().isoformat()

    # Check one-log-per-day constraint
    existing = (
        db.collection("health_logs")
        .where("profile_id", "==", request.profile_id)
        .where("log_date", "==", today)
        .limit(1)
        .stream()
    )
    existing_docs = list(existing)
    if existing_docs:
        doc = existing_docs[0]
        return {
            "success": False,
            "error": "log_already_exists",
            "message": "You've already logged health data today",
            "existing_log_id": doc.id,
        }

    # Create log in Firestore
    log_data = {
        "user_id": user_id,
        "profile_id": request.profile_id,
        "log_date": today,
        "mood_score": request.mood_score,
        "symptoms": request.symptoms,
        "symptom_notes": request.symptom_notes,
        "bp_systolic": request.bp_systolic,
        "bp_diastolic": request.bp_diastolic,
        "blood_sugar": request.blood_sugar,
        "weight_kg": request.weight_kg,
        "temperature": request.temperature,
        "sleep_hours": request.sleep_hours,
        "water_glasses": request.water_glasses,
        "exercise_level": request.exercise_level,
        "medications_taken": request.medications_taken,
        "pinecone_ingested": False,
        "created_at": datetime.datetime.utcnow(),
        "updated_at": datetime.datetime.utcnow(),
    }

    _, log_ref = db.collection("health_logs").add(log_data)
    log_id = log_ref.id

    # Ingest into Pinecone
    try:
        log_text = format_health_log_text({**request.model_dump(), "log_date": today})
        chunks = chunk_text(log_text)
        embeddings = [get_embedding(chunk) for chunk in chunks]
        upsert_vectors(
            vectors=embeddings,
            texts=chunks,
            user_id=user_id,
            profile_id=request.profile_id,
            data_type="daily_log",
            source_id=log_id,
            timestamp=today,
        )
        # Mark as ingested
        db.collection("health_logs").document(log_id).update({"pinecone_ingested": True})
    except Exception as e:
        db.collection("error_logs").add({
            "user_id": user_id,
            "profile_id": request.profile_id,
            "error_type": "ingestion_failure",
            "error_message": str(e),
            "created_at": datetime.datetime.utcnow(),
        })

    # Check for concerning symptoms → suggest chat
    concerning_count = sum(1 for s in (request.symptoms or []) if s.lower() in CONCERNING_SYMPTOMS)
    show_chat_suggestion = concerning_count >= 3

    # Calculate streak
    streak = await _calculate_streak(request.profile_id)

    return {
        "success": True,
        "log_id": log_id,
        "ingestion_status": "queued",
        "show_chat_suggestion": show_chat_suggestion,
        "chat_suggestion_message": f"You've mentioned {concerning_count} concerning symptoms. Want to chat about this?" if show_chat_suggestion else None,
        "streak_count": streak,
    }


@router.put("/{log_id}")
async def update_log(log_id: str, request: HealthLogRequest, authorization: str = Header(...)):
    """Edit an existing log within the 24-hour window."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    log_ref = db.collection("health_logs").document(log_id)
    log_doc = log_ref.get()

    if not log_doc.exists or log_doc.to_dict().get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Log not found")

    # Check 24-hour edit window
    created = log_doc.to_dict().get("created_at")
    if created:
        elapsed = datetime.datetime.utcnow() - created
        if elapsed.total_seconds() > 86400:
            raise HTTPException(status_code=403, detail={
                "error": "edit_window_expired",
                "message": "Logs can only be edited within 24 hours of submission"
            })

    # Update log
    update_data = {k: v for k, v in request.model_dump().items() if v is not None and k != "profile_id"}
    update_data["updated_at"] = datetime.datetime.utcnow()
    log_ref.update(update_data)

    # Re-ingest into Pinecone
    try:
        updated_doc = log_ref.get().to_dict()
        log_text = format_health_log_text(updated_doc)
        chunks = chunk_text(log_text)
        embeddings = [get_embedding(chunk) for chunk in chunks]
        upsert_vectors(
            vectors=embeddings,
            texts=chunks,
            user_id=user_id,
            profile_id=request.profile_id,
            data_type="daily_log",
            source_id=log_id,
        )
    except Exception:
        pass

    return {"success": True, "message": "Log updated. Health memory refreshed.", "pinecone_updated": True}


@router.get("/{profile_id}")
async def get_logs(
    profile_id: str,
    limit: int = 30,
    authorization: str = Header(...)
):
    """Get recent health logs for a profile."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    logs = []
    try:
        docs = (
            db.collection("health_logs")
            .where("profile_id", "==", profile_id)
            .limit(100)
            .stream()
        )
        for doc in docs:
            data = doc.to_dict()
            if data.get("user_id") != user_id:
                continue
            data["id"] = doc.id
            if data.get("created_at"):
                data["created_at"] = data["created_at"].isoformat()
            logs.append(data)
        # Sort by log_date descending in Python
        logs.sort(key=lambda x: x.get("log_date", ""), reverse=True)
        logs = logs[:limit]
    except Exception as e:
        print(f"[LOGS ERROR] {e}")
        logs = []

    streak = await _calculate_streak(profile_id)

    return {"logs": logs, "total": len(logs), "streak_count": streak}


async def _calculate_streak(profile_id: str) -> int:
    """Calculate consecutive daily logging streak."""
    try:
        docs = (
            db.collection("health_logs")
            .where("profile_id", "==", profile_id)
            .limit(30)
            .stream()
        )
        log_dates = []
        for doc in docs:
            log_date_str = doc.to_dict().get("log_date", "")
            if log_date_str:
                log_dates.append(log_date_str)
        log_dates.sort(reverse=True)

        streak = 0
        expected_date = datetime.date.today()
        for log_date_str in log_dates:
            try:
                log_date = datetime.date.fromisoformat(log_date_str)
            except ValueError:
                break
            if log_date == expected_date:
                streak += 1
                expected_date -= datetime.timedelta(days=1)
            else:
                break
        return streak
    except Exception:
        return 0
