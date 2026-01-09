def assess_burnout(speech_rate: float, word_count: int, text: str):
    score = 0
    reasons = []

    text_lower = text.lower()

    # Emotional exhaustion keywords
    emotional_keywords = [
        "overwhelming", "exhausted", "fatigue", "drained", "burnout",
        "emotionally", "tired", "pressure", "stress", "anxious", "detached"
    ]

    # Workload keywords
    workload_keywords = [
        "long shifts", "no rest", "night duty", "overwork",
        "constant decision", "too many patients", "no break", "busy"
    ]

    # Speech rate heuristic (slow + heavy content is also a risk)
    if speech_rate > 10:
        score += 2
        reasons.append("Rapid speech pattern detected")

    if speech_rate < 6:
        score += 1
        reasons.append("Slowed speech pattern detected")

    # Emotional language
    if any(k in text_lower for k in emotional_keywords):
        score += 2
        reasons.append("Emotional exhaustion indicators")

    # Workload signals
    if any(k in text_lower for k in workload_keywords):
        score += 2
        reasons.append("High workload indicators")

    # Length heuristic (long venting = risk)
    if word_count > 50:
        score += 1
        reasons.append("Extended emotional expression")

    # Final risk mapping
    if score <= 2:
        risk = "Low"
    elif score <= 4:
        risk = "Medium"
    else:
        risk = "High"

    return {
        "risk_level": risk,
        "score": score,
        "reasons": reasons
    }
