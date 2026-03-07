"""
Text chunking service for the RAG pipeline.
Splits long text into overlapping chunks for vector embedding.
Strategy from PRD: 300-word chunks with 50-word overlap.
"""


def chunk_text(text: str, chunk_size: int = 300, overlap: int = 50) -> list[str]:
    """
    Split text into chunks of approximately chunk_size words with overlap.

    Rules from PRD:
    - Under 200 words → single chunk, no splitting
    - 200-500 words → 2 chunks with 50-word overlap
    - 500+ words → chunks of 300 words, 50-word overlap
    - Maximum 10 chunks per source document
    """
    words = text.split()
    total_words = len(words)

    # Short text — no chunking needed
    if total_words < 200:
        return [text]

    chunks = []
    start = 0

    while start < total_words and len(chunks) < 10:
        end = start + chunk_size
        chunk_words = words[start:end]
        chunks.append(" ".join(chunk_words))

        # Move forward by (chunk_size - overlap) words
        start += chunk_size - overlap

    return chunks


def format_health_log_text(log_data: dict) -> str:
    """
    Convert a daily health log dict into a structured text paragraph
    for embedding and RAG retrieval.
    """
    parts = [f"Daily health log for {log_data.get('log_date', 'unknown date')}."]

    if log_data.get("mood_score"):
        parts.append(f"Mood score: {log_data['mood_score']}/10.")

    symptoms = log_data.get("symptoms", [])
    if symptoms:
        parts.append(f"Symptoms reported: {', '.join(symptoms)}.")

    if log_data.get("symptom_notes"):
        parts.append(f"Symptom notes: {log_data['symptom_notes']}.")

    if log_data.get("bp_systolic") and log_data.get("bp_diastolic"):
        parts.append(f"Blood pressure: {log_data['bp_systolic']}/{log_data['bp_diastolic']}.")

    if log_data.get("blood_sugar"):
        parts.append(f"Blood sugar: {log_data['blood_sugar']}.")

    if log_data.get("weight_kg"):
        parts.append(f"Weight: {log_data['weight_kg']} kg.")

    if log_data.get("temperature"):
        parts.append(f"Temperature: {log_data['temperature']}°F.")

    if log_data.get("sleep_hours") is not None:
        parts.append(f"Sleep: {log_data['sleep_hours']} hours.")

    if log_data.get("water_glasses") is not None:
        parts.append(f"Water intake: {log_data['water_glasses']} glasses.")

    if log_data.get("exercise_level"):
        parts.append(f"Exercise: {log_data['exercise_level']}.")

    meds = log_data.get("medications_taken", {})
    if meds:
        med_parts = [f"{med} {status}" for med, status in meds.items()]
        parts.append(f"Medications: {', '.join(med_parts)}.")

    return " ".join(parts)


def format_profile_text(profile_data: dict) -> str:
    """
    Convert a user profile dict into a structured text paragraph
    for initial RAG ingestion during onboarding.
    """
    parts = [f"Health profile for {profile_data.get('name', 'unknown')}."]

    if profile_data.get("age"):
        parts.append(f"Age: {profile_data['age']}.")

    if profile_data.get("gender"):
        parts.append(f"Gender: {profile_data['gender']}.")

    if profile_data.get("height_cm"):
        parts.append(f"Height: {profile_data['height_cm']} cm.")

    if profile_data.get("weight_kg"):
        parts.append(f"Weight: {profile_data['weight_kg']} kg.")

    if profile_data.get("city"):
        parts.append(f"City: {profile_data['city']}.")

    conditions = profile_data.get("conditions", [])
    if conditions and conditions != ["none"]:
        parts.append(f"Existing conditions: {', '.join(conditions)}.")

    if profile_data.get("medications"):
        parts.append(f"Current medications: {profile_data['medications']}.")

    if profile_data.get("allergies"):
        parts.append(f"Known allergies: {profile_data['allergies']}.")

    family_history = profile_data.get("family_history", [])
    if family_history:
        parts.append(f"Family history: {', '.join(family_history)}.")

    goals = profile_data.get("health_goals", [])
    if goals:
        parts.append(f"Health goals: {', '.join(goals)}.")

    return " ".join(parts)
