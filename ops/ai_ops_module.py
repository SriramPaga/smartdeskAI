from typing import Tuple


def predict_category_and_time(text: str, sentiment_score: float) -> Tuple[str, str, int]:
    lowered = text.lower()

    # Default values
    category = "General"
    priority = "Low"
    estimated_hours = 8  # default low-priority request

    # Keyword groups for broader classification (very simple rule-based approach)
    hardware_keywords = ["keyboard", "mouse", "monitor", "printer", "laptop", "desktop", "cpu", "screen"]
    software_keywords = ["application", "app", "software", "program", "bug", "crash", "error", "update", "install"]
    network_keywords = ["wifi", "wi-fi", "network", "lan", "vpn", "internet", "connection", "offline", "latency"]
    access_keywords = ["login", "log in", "password", "account", "locked", "access denied", "authentication"]
    infra_keywords = ["server", "database", "storage", "down", "outage", "failure", "cluster"]

    # 1) Category detection
    if any(k in lowered for k in infra_keywords):
        category = "Infrastructure"
    elif any(k in lowered for k in hardware_keywords):
        category = "Hardware"
    elif any(k in lowered for k in network_keywords):
        category = "Network"
    elif any(k in lowered for k in software_keywords):
        category = "Software"
    elif any(k in lowered for k in access_keywords):
        category = "Access Control"
    else:
        category = "General"

    # 2) Priority rules (very simplified ITIL-style thinking: impact/urgency) [web:98][web:101][web:109]
    # Start from Medium for most technical issues
    priority = "Medium"

    # Words that usually indicate high urgency
    high_urgency_keywords = ["down", "cannot", "can't", "urgent", "asap", "critical", "emergency", "outage"]

    if any(k in lowered for k in high_urgency_keywords):
        priority = "High"

    # Extremely negative sentiment can also bump priority
    if sentiment_score < -0.5:
        priority = "High"

    # Very positive or neutral sentiment with no urgency → Low
    if sentiment_score > 0.2 and not any(k in lowered for k in high_urgency_keywords):
        priority = "Low"

    # 3) Estimated resolution time (simple approximation, in hours) [web:97][web:100][web:103]
    if priority == "High":
        # High-priority incidents often have aggressive SLAs in real life
        estimated_hours = 4
    elif priority == "Medium":
        estimated_hours = 8
    else:  # Low
        estimated_hours = 24

    # Slight adjustment by category (purely illustrative)
    if category == "Infrastructure" and priority == "High":
        # Infra outages often need more coordination
        estimated_hours = 6
    elif category == "Hardware" and priority != "Low":
        # Hardware often needs physical replacement / vendor
        estimated_hours += 4

    return category, priority, estimated_hours


if __name__ == "__main__":
    # Simple manual tests
    tests = [
        "The server is down and everything crashed.",
        "I cannot login, it says wrong password.",
        "The UI looks a bit slow but works.",
    ]
    for t in tests:
        cat, pri, hrs = predict_category_and_time(t, sentiment_score=0.0)
        print(f"Text: {t}\n -> Category: {cat}, Priority: {pri}, ETA: {hrs}h\n")
