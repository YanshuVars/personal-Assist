"""
RAG Service — The core AI pipeline of MedicFriend.
Orchestrates: Emergency Check → Embed → Pinecone Query → Prompt Build → Gemini Generate → Save
"""
from google import genai
from google.genai import types
import json
import re
import os
import time

from services.embedding_service import get_query_embedding
from services.pinecone_service import query_vectors
from services.emergency_service import check_emergency
from services.prompt_builder import build_chat_prompt
from services.firebase_service import db

# Initialize Gemini client
_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Model fallback chain — try each in order until one works
MODEL_CHAIN = [
    "gemini-2.5-flash-lite",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
]


def parse_action_card(response_text: str) -> tuple[str, dict | None]:
    """
    Parse the AI response to extract conversational text and action card JSON.
    The action card is wrapped in ```action_card``` markers.
    """
    # Try to find action_card JSON block
    pattern = r"```action_card\s*\n(.*?)\n```"
    match = re.search(pattern, response_text, re.DOTALL)

    if match:
        conversational_text = response_text[:match.start()].strip()
        try:
            action_card = json.loads(match.group(1))
            return conversational_text, action_card
        except json.JSONDecodeError:
            return response_text, None

    return response_text, None


async def process_chat_message(
    user_id: str,
    profile_id: str,
    message: str,
    profile_data: dict = None
) -> dict:
    """
    The main RAG pipeline. Processes a user message end-to-end.

    Flow:
    1. Emergency classifier (before anything else)
    2. Embed message
    3. Query Pinecone for relevant health context
    4. Fetch user profile from Firestore
    5. Build prompt with all context
    6. Generate response with Gemini
    7. Parse into conversational text + action card
    """

    # Step 1: Emergency Check — must run first, must be fast
    emergency = check_emergency(message)
    if emergency:
        # Log emergency event to Firestore
        db.collection("emergency_logs").add({
            "user_id": user_id,
            "profile_id": profile_id,
            "trigger_message": message,
            "keywords_matched": emergency["keywords_matched"],
            "created_at": __import__("datetime").datetime.utcnow(),
        })
        return {
            "response_type": "emergency",
            "emergency_data": emergency,
        }

    # Step 2: Get user profile if not provided
    if not profile_data:
        profile_ref = db.collection("family_profiles").document(profile_id)
        profile_doc = profile_ref.get()
        profile_data = profile_doc.to_dict() if profile_doc.exists else {}

    print(f"\n{'='*60}", flush=True)
    print(f"[RAG PIPELINE] Processing message for user={user_id[:8]}... profile={profile_id[:8]}...", flush=True)
    print(f"[RAG PIPELINE] User message: {message[:100]}...", flush=True)
    print(f"[RAG PIPELINE] Profile data keys: {list(profile_data.keys())}", flush=True)

    # Step 3: Embed the user message for semantic search
    try:
        query_embedding = get_query_embedding(message)
        print(f"[RAG PIPELINE] ✅ Query embedding generated, dimensions: {len(query_embedding)}", flush=True)
    except Exception as e:
        print(f"[RAG PIPELINE] ❌ EMBEDDING FAILED: {e}", flush=True)
        query_embedding = None

    # Step 4: Query Pinecone for relevant health history
    retrieved_contexts = []
    if query_embedding:
        try:
            retrieved_contexts = query_vectors(
                query_embedding=query_embedding,
                user_id=user_id,
                profile_id=profile_id,
                top_k=5
            )
            print(f"[RAG PIPELINE] ✅ Pinecone returned {len(retrieved_contexts)} results", flush=True)
            for i, ctx in enumerate(retrieved_contexts):
                print(f"  [CONTEXT {i+1}] type={ctx.get('data_type','?')} score={ctx.get('score','?'):.3f} text={ctx.get('text','')[:80]}...", flush=True)
        except Exception as e:
            print(f"[RAG PIPELINE] ❌ PINECONE QUERY FAILED: {e}", flush=True)
            retrieved_contexts = []
    else:
        print(f"[RAG PIPELINE] ⚠️ Skipping Pinecone query — no embedding available", flush=True)

    if not retrieved_contexts:
        print(f"[RAG PIPELINE] ⚠️ NO CONTEXT RETRIEVED — AI will respond generically!", flush=True)

    # Step 5: Fetch recent chat history from Firestore
    chat_history = []
    try:
        chat_ref = (
            db.collection("chat_history")
            .where("profile_id", "==", profile_id)
            .limit(20)
        )
        all_msgs = [doc.to_dict() for doc in chat_ref.stream()]
        # Sort by created_at in Python to avoid composite index requirement
        all_msgs.sort(key=lambda x: x.get("created_at", ""), reverse=False)
        chat_history = all_msgs[-3:]  # Last 3 messages (reduced for token limits)
        print(f"[RAG PIPELINE] ✅ Chat history: {len(all_msgs)} total, using last {len(chat_history)}", flush=True)
    except Exception as e:
        print(f"[RAG PIPELINE] ⚠️ Chat history fetch failed: {e}", flush=True)
        chat_history = []  # Don't fail if we can't get history

    # Step 6: Build prompt
    messages = build_chat_prompt(
        user_message=message,
        user_profile=profile_data,
        retrieved_contexts=retrieved_contexts,
        chat_history=chat_history,
    )
    print(f"[RAG PIPELINE] ✅ Prompt built with {len(messages)} messages", flush=True)

    # Step 7: Generate response with Gemini — try models until one works
    # Convert messages to the format expected by google.genai
    contents = []
    for msg in messages:
        role = msg["role"]
        parts_text = msg["parts"]
        contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=p) for p in parts_text]
            )
        )

    response_text = None
    last_error = None

    for model_name in MODEL_CHAIN:
        try:
            print(f"[RAG] Trying model: {model_name}", flush=True)
            response = _client.models.generate_content(
                model=model_name,
                contents=contents,
                config=types.GenerateContentConfig(
                    temperature=0.7,
                    max_output_tokens=1024,
                ),
            )
            response_text = response.text
            if response_text:
                print(f"[RAG] ✅ Success with {model_name} ({len(response_text)} chars)", flush=True)
                break
        except Exception as e:
            last_error = e
            error_str = str(e).lower()
            if "quota" in error_str or "429" in error_str or "resource" in error_str:
                print(f"[RAG] {model_name} quota exhausted, trying next...", flush=True)
                continue
            else:
                print(f"[RAG] {model_name} error: {str(e)[:100]}", flush=True)
                continue

    if response_text is None:
        raise Exception(f"All Gemini models failed. Last error: {last_error}")

    # Step 8: Parse response into conversational text + action card
    conversational_text, action_card = parse_action_card(response_text)

    # Step 9: Determine context used for transparency
    context_used = [
        {"data_type": ctx["data_type"], "date": ctx.get("timestamp", "")}
        for ctx in retrieved_contexts
    ]

    print(f"[RAG PIPELINE] ✅ Pipeline complete. Context used: {len(context_used)} items", flush=True)
    print(f"{'='*60}\n", flush=True)

    return {
        "response_type": "normal",
        "conversational_text": conversational_text,
        "action_card": action_card,
        "context_used": context_used,
    }
