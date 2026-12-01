def assess_criticality(domain, task):
    domain = domain.lower()
    task = task.lower()

    high_risk_domains = [
        "medical",
        "healthcare",
        "banking",
        "aviation"
    ]

    high_risk_keywords = [
        "diagnosis",
        "prescription",
        "surgery",
        "treatment",
        "emergency"
    ]

    if domain in high_risk_domains:
        return {
            "criticality": "HIGH",
            "human_approval": True,
            "automation_level": "Decision support only"
        }

    if any(word in task for word in high_risk_keywords):
        return {
            "criticality": "HIGH",
            "human_approval": True,
            "automation_level": "Decision support only"
        }

    if domain == "ecommerce":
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