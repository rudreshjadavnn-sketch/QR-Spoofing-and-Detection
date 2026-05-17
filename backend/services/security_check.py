import re

def check_security(url):
    score = 0
    reasons = []

    url_lower = url.lower()

    # 1. HTTP instead of HTTPS
    if url_lower.startswith("http://"):
        score += 2
        reasons.append("Uses HTTP (not secure)")

    # 2. Strong suspicious keywords (HIGH RISK)
    high_risk_keywords = ["fake", "payment", "pay", "wallet", "upi"]

    for word in high_risk_keywords:
        if word in url_lower:
            score += 3   # 🔥 strong weight
            reasons.append(f"High-risk keyword '{word}' detected")

    # 3. Normal suspicious keywords
    keywords = ["login", "verify", "bank", "update", "secure", "account"]

    for word in keywords:
        if word in url_lower:
            score += 1
            reasons.append(f"Contains '{word}'")

    # 4. Too many dots
    if url.count(".") > 3:
        score += 2
        reasons.append("Too many subdomains")

    # 5. Long URL
    if len(url) > 75:
        score += 1
        reasons.append("Long URL")

    # 6. IP address
    if re.search(r'\d+\.\d+\.\d+\.\d+', url):
        score += 3
        reasons.append("IP address used")

    # 🔥 FINAL DECISION (UPDATED)
    if score >= 5:
        return "Unsafe ❌", reasons
    elif score >= 2:
        return "Suspicious ⚠️", reasons
    else:
        return "Safe ✅", reasons