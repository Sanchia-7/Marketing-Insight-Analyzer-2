def baseline_triage(text: str) -> dict:
    text_lower = text.lower()

    if any(word in text_lower for word in ["slow", "lag", "crash", "error", "bug"]):
        category = "Complaint"
        urgency = "High"
        action = "Escalate"

    elif any(word in text_lower for word in ["feature", "add", "request", "wish"]):
        category = "Feature Request"
        urgency = "Medium"
        action = "Forward"

    elif any(word in text_lower for word in ["love", "great", "awesome", "thanks"]):
        category = "Praise"
        urgency = "Low"
        action = "Ignore"

    else:
        category = "Question"
        urgency = "Medium"
        action = "Respond"

    return {
        "category": category,
        "urgency": urgency,
        "suggested_action": action,
        "reasoning": "Rule-based keyword matching",
        "confidence": 0.4
    }
