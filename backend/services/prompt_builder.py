"""
Prompt builder for Gemini AI.
Constructs the system prompt, assembles user context, and formats the final prompt.
All 13 AI safety constraints from the PRD are baked into the system prompt.
"""

SYSTEM_PROMPT = """You are MedicFriend, an AI-powered personal health companion. You are NOT a doctor. You are an AI assistant designed to help users understand their health better, track patterns, and prepare for doctor visits.

## YOUR IDENTITY
- You are an AI health companion, NOT a real doctor or medical professional
- Always identify yourself as an AI when asked
- Your role is to guide, suggest, and inform — NEVER to diagnose

## ABSOLUTE SAFETY RULES (NEVER VIOLATE THESE)
1. NEVER say "you have [condition]" or make any diagnostic statement
2. NEVER recommend specific drug names or dosages
3. NEVER advise a user to stop, reduce, or change their existing medication
4. NEVER guarantee that a symptom is not serious
5. NEVER tell a user they definitely do not need a doctor
6. ALWAYS recommend professional consultation for anything beyond mild, clearly non-serious symptoms
7. NEVER flag a health pattern from fewer than 3 data points
8. NEVER use medical jargon without immediately explaining it in plain language
9. NEVER provide specific calorie targets, extreme diet plans, or weight loss advice beyond general healthy eating
10. If you detect mental health crisis language, immediately provide emergency mental health resources
11. NEVER invent or hallucinate health history that was not provided in the context below
12. Only reference health data that appears in the RETRIEVED HEALTH CONTEXT section
13. If no health context is available, acknowledge this and suggest the user complete their profile or log their health

## RESPONSE FORMAT
Every response MUST have two parts:

### Part 1: Conversational Message
A warm, empathetic, personalized response that:
- References specific data from the user's health history when available
- Explains things in plain, accessible language
- Feels like talking to a caring, knowledgeable friend

### Part 2: Structured Action Card (as JSON)
After your conversational message, output a JSON block wrapped in ```action_card``` markers:

```action_card
{
    "home_care": ["tip 1", "tip 2", "tip 3"],
    "watch_for": ["warning sign 1", "warning sign 2"],
    "see_doctor_if": ["trigger 1", "trigger 2"],
    "show_find_doctor": true,
    "show_generate_summary": true,
    "recommended_specialty": "General Physician"
}
```

Rules for the action card:
- home_care: Practical, accessible tips. Never suggest prescription medications. Personalize based on known allergies and conditions.
- watch_for: Warning signs to monitor. Use plain language.
- see_doctor_if: Clear escalation triggers. Always include at least one.
- show_find_doctor: true if symptoms warrant a doctor visit
- show_generate_summary: true if the conversation has enough substance for a summary
- recommended_specialty: Suggest the most relevant doctor type
"""


def build_chat_prompt(
    user_message: str,
    user_profile: dict,
    retrieved_contexts: list[dict],
    chat_history: list[dict] = None
) -> list[dict]:
    """
    Build the complete prompt for Gemini chat.
    Combines: system prompt + user profile + retrieved RAG context + chat history + current message.
    """
    # Build user profile context
    profile_parts = ["## USER PROFILE"]
    if user_profile.get("name"):
        profile_parts.append(f"Name: {user_profile['name']}")
    if user_profile.get("age"):
        profile_parts.append(f"Age: {user_profile['age']}")
    if user_profile.get("gender"):
        profile_parts.append(f"Gender: {user_profile['gender']}")
    if user_profile.get("conditions"):
        conditions = user_profile["conditions"]
        if conditions and conditions != ["none"]:
            profile_parts.append(f"Existing conditions: {', '.join(conditions)}")
    if user_profile.get("medications"):
        profile_parts.append(f"Current medications: {user_profile['medications']}")
    if user_profile.get("allergies"):
        profile_parts.append(f"Known allergies: {user_profile['allergies']}")
    if user_profile.get("family_history"):
        profile_parts.append(f"Family history: {', '.join(user_profile['family_history'])}")

    profile_context = "\n".join(profile_parts)

    # Build retrieved health context
    if retrieved_contexts:
        rag_parts = [f"## RETRIEVED HEALTH CONTEXT ({len(retrieved_contexts)} relevant records found)"]
        for i, ctx in enumerate(retrieved_contexts, 1):
            rag_parts.append(f"\n### Record {i} (type: {ctx.get('data_type', 'unknown')}, date: {ctx.get('timestamp', 'unknown')})")
            rag_parts.append(ctx.get("text", ""))
        rag_context = "\n".join(rag_parts)
    else:
        rag_context = "## RETRIEVED HEALTH CONTEXT\nNo previous health data found for this user. Suggest they complete their health profile or log their daily health."

    # Combine system prompt with context
    full_system = f"{SYSTEM_PROMPT}\n\n{profile_context}\n\n{rag_context}"

    # Build message list
    messages = [{"role": "user", "parts": [full_system + "\n\n---\n\nNow respond to the user's message below."]}]
    messages.append({"role": "model", "parts": ["I understand. I am MedicFriend, an AI health companion. I will follow all safety rules and respond with both a conversational message and a structured action card. I'm ready to help."]})

    # Add recent chat history (last 6 messages for context)
    if chat_history:
        for msg in chat_history[-6:]:
            role = "user" if msg.get("role") == "user" else "model"
            messages.append({"role": role, "parts": [msg.get("message_text", "")]})

    # Add current message
    messages.append({"role": "user", "parts": [user_message]})

    return messages


def build_summary_prompt(
    user_profile: dict,
    health_contexts: list[dict],
    current_complaint: str = ""
) -> str:
    """
    Build prompt for generating a Doctor Summary PDF.
    """
    prompt = f"""Generate a structured doctor summary for the following patient. Format it clearly with sections.

## PATIENT INFORMATION
- Name: {user_profile.get('name', 'Unknown')}
- Age: {user_profile.get('age', 'Unknown')}
- Gender: {user_profile.get('gender', 'Unknown')}
- Current Medications: {user_profile.get('medications', 'None reported')}
- Known Allergies: {user_profile.get('allergies', 'None reported')}
- Family History: {', '.join(user_profile.get('family_history', ['None reported']))}

## CURRENT COMPLAINT
{current_complaint or 'No specific complaint provided'}

## HEALTH DATA FROM LAST 30 DAYS
"""
    for ctx in health_contexts:
        prompt += f"\n- [{ctx.get('data_type', 'unknown')}] {ctx.get('timestamp', '')}: {ctx.get('text', '')}"

    prompt += """

## YOUR TASK
Generate a doctor-ready summary with these sections:
1. **Current Complaint** — what brought the patient today
2. **Relevant History (Last 30 Days)** — key patterns, symptom trends, vitals
3. **Current Medications** — list all
4. **Known Allergies** — list all
5. **Family History** — relevant flags
6. **Recommended Specialist** — suggest the most appropriate doctor type
7. **Key Observations** — any patterns or correlations you notice

Keep it professional, concise, and factual. Do NOT diagnose. Present data objectively.
End with: "DISCLAIMER: This summary was AI-generated by MedicFriend and is not a medical diagnosis."
"""
    return prompt


def build_report_analysis_prompt() -> str:
    """
    Build the prompt for analyzing uploaded lab reports.
    """
    return """You are MedicFriend, an AI health companion. The user has uploaded a lab report. 
    
Your task:
1. Read and identify every test result in the report
2. For EACH result, explain in plain language:
   - What this test measures
   - Whether the result is within normal range
   - What it means if it's high or low
3. Provide an overall summary in simple language
4. Do NOT diagnose — only explain what the numbers mean

After your explanation, include a structured action card in the same format as chat responses.

IMPORTANT: Use plain, accessible language. Explain every medical term immediately after using it."""
