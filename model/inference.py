def compute_confidence(features):
    score = 0.0

    if features["power_w"] > 1000:
        score += 0.3
    if features["motion"] == 1:
        score += 0.25
    if features["door_recent"] == 0:
        score += 0.15
    if features["hour"] >= 20:
        score += 0.2
    if features["manual_override"] == 1:
        score -= 0.4

    return min(max(score, 0.3), 0.95)


def predict(features):
    confidence = compute_confidence(features)

    # ---- Intent Logic ----
    if confidence > 0.75:
        intent = "FORGOTTEN"
        decision = "RECOMMEND_FORGOTTEN"
    elif confidence > 0.55:
        intent = "COMFORT"
        decision = "NO_ACTION_LOW_CONFIDENCE"
    else:
        intent = "SLEEP"
        decision = "NO_ACTION_SLEEP"

    return intent, confidence, decision
