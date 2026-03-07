"""
Chat router — Primary AI chat endpoint with RAG pipeline.
"""
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
import datetime

from services.firebase_service import db, get_user_id
from services.rag_service import process_chat_message
from services.embedding_service import get_embedding
from services.pinecone_service import upsert_vectors
from services.chunking_service import chunk_text

router = APIRouter()


class ChatRequest(BaseModel):
    profile_id: str
    message: str


@router.post("")
async def chat(request: ChatRequest, authorization: str = Header(...)):
    """
    Primary chat endpoint.
    Flow: Emergency Check → RAG Retrieval → Gemini Generate → Save → Return
    """
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Verify profile belongs to user
    profile_ref = db.collection("family_profiles").document(request.profile_id)
    profile_doc = profile_ref.get()
    if not profile_doc.exists or profile_doc.to_dict().get("user_id") != user_id:
        raise HTTPException(status_code=404, detail="Profile not found")

    profile_data = profile_doc.to_dict()

    # Check if onboarding is complete
    if not profile_data.get("onboarding_complete"):
        return {
            "success": True,
            "response_type": "no_history",
            "message": "To give you personalized guidance, I need to know more about you first. Please complete your health profile — it takes under 3 minutes.",
            "action": "complete_profile",
        }

    try:
        # Save user message to Firestore
        user_msg_ref = db.collection("chat_history").add({
            "user_id": user_id,
            "profile_id": request.profile_id,
            "role": "user",
            "message_text": request.message,
            "action_card": None,
            "is_emergency": False,
            "created_at": datetime.datetime.utcnow(),
        })

        # Run the full RAG pipeline
        result = await process_chat_message(
            user_id=user_id,
            profile_id=request.profile_id,
            message=request.message,
            profile_data=profile_data,
        )

        if result["response_type"] == "emergency":
            # Save emergency response to chat history
            db.collection("chat_history").add({
                "user_id": user_id,
                "profile_id": request.profile_id,
                "role": "assistant",
                "message_text": result["emergency_data"]["explanation"],
                "action_card": None,
                "is_emergency": True,
                "created_at": datetime.datetime.utcnow(),
            })
            return {"success": True, **result}

        # Save AI response to Firestore
        ai_msg_data = {
            "user_id": user_id,
            "profile_id": request.profile_id,
            "role": "assistant",
            "message_text": result["conversational_text"],
            "action_card": result.get("action_card"),
            "is_emergency": False,
            "created_at": datetime.datetime.utcnow(),
        }
        db.collection("chat_history").add(ai_msg_data)

        # Ingest conversation into Pinecone (async — after response sent)
        try:
            convo_text = f"User asked: {request.message}\nMedicFriend responded: {result['conversational_text']}"
            chunks = chunk_text(convo_text)
            embeddings = [get_embedding(chunk) for chunk in chunks]
            upsert_vectors(
                vectors=embeddings,
                texts=chunks,
                user_id=user_id,
                profile_id=request.profile_id,
                data_type="conversation",
            )
        except Exception:
            pass  # Don't fail the response if ingestion fails

        return {
            "success": True,
            "response_type": "normal",
            "conversational_text": result["conversational_text"],
            "action_card": result.get("action_card"),
            "context_used": result.get("context_used", []),
        }

    except Exception as e:
        import traceback
        error_detail = traceback.format_exc()
        print(f"[CHAT ERROR] {error_detail}")
        # Log error to Firestore
        try:
            db.collection("error_logs").add({
                "user_id": user_id,
                "error_type": "chat_failure",
                "error_message": str(e),
                "error_traceback": error_detail,
                "created_at": datetime.datetime.utcnow(),
            })
        except Exception:
            pass
        raise HTTPException(
            status_code=500,
            detail=f"Chat service error: {str(e)}"
        )


@router.get("/{profile_id}/history")
async def get_chat_history(
    profile_id: str,
    limit: int = 50,
    authorization: str = Header(...)
):
    """Load conversation history for a profile."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    messages = []
    try:
        docs = (
            db.collection("chat_history")
            .where("profile_id", "==", profile_id)
            .limit(100)
            .stream()
        )
        for doc in docs:
            data = doc.to_dict()
            # Only include messages belonging to this user
            if data.get("user_id") != user_id:
                continue
            data["id"] = doc.id
            # Convert datetime to string
            if data.get("created_at"):
                data["created_at"] = data["created_at"].isoformat()
            messages.append(data)
        # Sort in Python to avoid composite index requirement
        messages.sort(key=lambda x: x.get("created_at", ""))
        messages = messages[-limit:]
    except Exception as e:
        print(f"[CHAT HISTORY ERROR] {e}")
        messages = []

    return {"messages": messages, "has_more": len(messages) == limit}
