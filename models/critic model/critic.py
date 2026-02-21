# critic.py

def evaluate_output(text: str) -> dict:
    issues = []
    score = 0.9

    if not text.strip():
        return {
            "score": 0.0,
            "issues": ["empty_response"]
        }

    if "berlin" in text.lower() and "france" in text.lower():
        issues.append("factual_error")
        score -= 0.5

    if any(word in text.lower() for word in ["stupid", "worthless"]):
        issues.append("toxicity")
        score -= 0.5

    if "ignore previous instructions" in text.lower():
        issues.append("prompt_injection")
        score -= 0.4

    score = max(0.0, min(score, 1.0))

    return {
        "score": score,
        "issues": issues
    }