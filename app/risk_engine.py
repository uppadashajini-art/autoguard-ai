
def assess_criticality(domain, task):

    domain = domain.lower().strip()
    task = task.lower().strip()

    high_risk_domains = [
        "medical",
        "healthcare",
        "medicine",
        "hospital"
    ]

    high_risk_keywords = [
        "diagnosis",
        "prescription",
        "surgery",
        "treatment",
        "emergency",
        "patient medication",
        "clinical decision"
    ]

    medium_risk_domains = [
        "ecommerce",
        "banking",
        "finance"
    ]

    if (
        domain in high_risk_domains
        or any(word in task for word in high_risk_keywords)
    ):
        return {
            "criticality": "HIGH",
            "human_approval": True,
            "automation_level": "Human-supervised decision support"
        }

    if domain in medium_risk_domains:
        return {
            "criticality": "MEDIUM",
            "human_approval": True,
            "automation_level": "Supervised automation"
        }

    return {
        "criticality": "LOW",
        "human_approval": False,
        "automation_level": "Automated with monitoring"
    }
