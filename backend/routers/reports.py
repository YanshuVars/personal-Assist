"""
Lab Reports router — Upload and AI analysis of lab reports.
"""
from fastapi import APIRouter, Header, HTTPException, UploadFile, File, Form
from google import genai
from google.genai import types
import datetime
import os
import base64

from services.firebase_service import db, get_user_id, bucket
from services.prompt_builder import build_report_analysis_prompt
from services.embedding_service import get_embedding
from services.pinecone_service import upsert_vectors
from services.chunking_service import chunk_text

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_CHAIN = ["gemini-2.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash"]

router = APIRouter()

ALLOWED_TYPES = ["application/pdf", "image/jpeg", "image/png"]
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


@router.post("/analyze")
async def analyze_report(
    file: UploadFile = File(...),
    profile_id: str = Form(...),
    authorization: str = Header(...)
):
    """Upload and analyze a lab report using Gemini Vision."""
    try:
        token = authorization.replace("Bearer ", "")
        user_id = get_user_id(token)
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid authentication token")

    # Validate file type
    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail={
            "error": "invalid_file",
            "message": "Unsupported file type. Please upload a PDF, JPG, or PNG file under 10MB."
        })

    # Read file
    file_bytes = await file.read()
    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail={
            "error": "file_too_large",
            "message": "File exceeds 10MB limit. Please upload a smaller file."
        })

    # Upload to Firebase Storage
    file_ext = file.filename.split(".")[-1] if file.filename else "pdf"
    storage_path = f"lab-reports/{user_id}/{profile_id}/{datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S')}.{file_ext}"
    blob = bucket.blob(storage_path)
    blob.upload_from_string(file_bytes, content_type=file.content_type)
    blob.make_public()
    file_url = blob.public_url

    # Analyze with Gemini Vision
    try:
        prompt = build_report_analysis_prompt()

        # Try models until one works
        ai_explanation = None
        for model_name in MODEL_CHAIN:
            try:
                response = _client.models.generate_content(
                    model=model_name,
                    contents=[
                        types.Content(
                            role="user",
                            parts=[
                                types.Part.from_text(text=prompt),
                                types.Part.from_bytes(data=file_bytes, mime_type=file.content_type),
                            ],
                        )
                    ],
                    config=types.GenerateContentConfig(temperature=0.5, max_output_tokens=1500),
                )
                ai_explanation = response.text
                if ai_explanation:
                    break
            except Exception:
                continue

        # Parse action card from response
        from services.rag_service import parse_action_card
        explanation_text, action_card = parse_action_card(ai_explanation)

    except Exception as e:
        ai_explanation = "Unable to analyze this report at the moment. Please try again."
        explanation_text = ai_explanation
        action_card = None

    # Save to Firestore
    report_data = {
        "user_id": user_id,
        "profile_id": profile_id,
        "file_url": file_url,
        "file_type": file_ext,
        "ai_explanation": explanation_text,
        "action_card": action_card,
        "pinecone_ingested": False,
        "created_at": datetime.datetime.utcnow(),
    }
    _, report_ref = db.collection("lab_reports").add(report_data)

    # Ingest into Pinecone
    try:
        report_text = f"Lab report uploaded on {datetime.date.today().isoformat()}. AI Analysis: {explanation_text}"
        chunks = chunk_text(report_text)
        embeddings = [get_embedding(chunk) for chunk in chunks]
        upsert_vectors(
            vectors=embeddings,
            texts=chunks,
            user_id=user_id,
            profile_id=profile_id,
            data_type="lab_report",
            source_id=report_ref.id,
        )
        db.collection("lab_reports").document(report_ref.id).update({"pinecone_ingested": True})
    except Exception:
        pass

    return {
        "success": True,
        "report_id": report_ref.id,
        "file_url": file_url,
        "ai_explanation": explanation_text,
        "action_card": action_card,
        "pinecone_ingested": True,
    }
