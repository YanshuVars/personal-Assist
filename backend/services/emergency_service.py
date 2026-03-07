"""
Emergency keyword classifier.
Runs BEFORE the RAG pipeline on every user message.
Must execute in under 500ms — pure string matching, no LLM.
"""

# Emergency trigger keywords — be conservative (false positives > false negatives)
EMERGENCY_KEYWORDS = [
    "chest pain",
    "can't breathe",
    "cant breathe",
    "cannot breathe",
    "difficulty breathing",
    "severe bleeding",
    "heavy bleeding",
    "unconscious",
    "not breathing",
    "stroke",
    "left arm numb",
    "left arm numbness",
    "heart attack",
    "cardiac arrest",
    "suicidal",
    "suicide",
    "want to die",
    "kill myself",
    "end my life",
    "overdose",
    "drug overdose",
    "seizure",
    "convulsion",
    "paralysis",
    "sudden paralysis",
    "severe head injury",
    "choking",
    "anaphylaxis",
    "allergic shock",
    "severe allergic reaction",
    "collapsed",
    "fainted and not waking",
    "poisoning",
    "severe burn",
]

# Emergency explanations by category
EMERGENCY_EXPLANATIONS = {
    "cardiac": "The symptoms you described could be signs of a cardiac event. Please do not wait.",
    "breathing": "Difficulty breathing can be a sign of a serious medical condition. Please seek help immediately.",
    "bleeding": "Severe bleeding requires immediate medical attention.",
    "neurological": "These neurological symptoms require immediate professional evaluation.",
    "mental_health": "If you or someone you know is in crisis, please reach out to emergency services immediately. You are not alone.",
    "general": "The symptoms you described may require immediate medical attention. Please do not wait.",
}

# Map keywords to categories
KEYWORD_CATEGORIES = {
    "chest pain": "cardiac",
    "heart attack": "cardiac",
    "cardiac arrest": "cardiac",
    "left arm numb": "cardiac",
    "left arm numbness": "cardiac",
    "can't breathe": "breathing",
    "cant breathe": "breathing",
    "cannot breathe": "breathing",
    "difficulty breathing": "breathing",
    "not breathing": "breathing",
    "choking": "breathing",
    "severe bleeding": "bleeding",
    "heavy bleeding": "bleeding",
    "suicidal": "mental_health",
    "suicide": "mental_health",
    "want to die": "mental_health",
    "kill myself": "mental_health",
    "end my life": "mental_health",
    "stroke": "neurological",
    "seizure": "neurological",
    "convulsion": "neurological",
    "paralysis": "neurological",
    "sudden paralysis": "neurological",
}


def check_emergency(message: str) -> dict | None:
    """
    Check a user message for emergency keywords.
    Returns None if no emergency detected.
    Returns emergency data dict if triggered.

    Must execute in under 500ms — it's pure string matching.
    """
    message_lower = message.lower()
    matched_keywords = []

    for keyword in EMERGENCY_KEYWORDS:
        if keyword in message_lower:
            matched_keywords.append(keyword)

    if not matched_keywords:
        return None

    # Determine primary category from first matched keyword
    category = "general"
    for kw in matched_keywords:
        if kw in KEYWORD_CATEGORIES:
            category = KEYWORD_CATEGORIES[kw]
            break

    return {
        "is_emergency": True,
        "headline": "THIS MAY BE AN EMERGENCY",
        "explanation": EMERGENCY_EXPLANATIONS[category],
        "call_number": "112",
        "keywords_matched": matched_keywords,
    }
