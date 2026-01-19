def baseline_triage(text: str) -> dict:
    text_lower = text.lower()

    if any(word in text_lower for word in ["slow", "lag", "crash", "error", "bug"]):
        category = "Complaint"
        urgency = "High"
        action = "Escalate"
        reasoning = "Detected negative performance keywords"

    elif any(word in text_lower for word in ["feature", "add", "request"]):
        category = "Feature Request"
        urgency = "Medium"
        action = "Forward"
        reasoning = "Feature request keywords found"

    elif any(word in text_lower for word in ["love", "great", "awesome"]):
        category = "Praise"
        urgency = "Low"
        action = "Ignore"
        reasoning = "Positive sentiment keywords"

    else:
        category = "Question"
        urgency = "Medium"
        action = "Respond"
        reasoning = "No strong sentiment indicators"

    return {
        "category": category,
        "urgency_level": urgency,
        "suggested_action": action,
        "reasoning": reasoning,
        "confidence": 0.4
    }
