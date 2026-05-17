def ai_detect(url):
    confidence = 0.6   # slightly higher base for good URLs
    url_lower = url.lower()

    # ✅ Positive signals
    if url_lower.startswith("https://"):
        confidence += 0.2
    if "google" in url_lower or "amazon" in url_lower:
        confidence += 0.1

    # ❌ Negative signals (STRONG)
    if "http://" in url_lower:
        confidence -= 0.3
    if "login" in url_lower:
        confidence -= 0.2
    if "verify" in url_lower:
        confidence -= 0.2
    if "fake" in url_lower:
        confidence -= 0.4
    if "payment" in url_lower:
        confidence -= 0.3
    if "bit.ly" in url_lower:
        confidence -= 0.3

    # Clamp value
    confidence = max(0, min(1, confidence))

    return round(confidence * 100, 2)