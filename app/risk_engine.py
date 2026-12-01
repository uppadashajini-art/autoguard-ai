
import re


HIGH_RISK_DOMAINS = {
    "medical",
    "healthcare",
    "medicine",
    "hospital",
    "clinical",
    "emergency services",
    "public safety",
    "aviation",
    "air traffic control",
    "critical infrastructure",
    "industrial control",
    "nuclear energy",
}

MEDIUM_RISK_DOMAINS = {
    "ecommerce",
    "banking",
    "finance",
    "financial services",
    "insurance",
    "human resources",
    "hr",
    "customer support",
    "cybersecurity",
    "transportation",
}

LOW_RISK_DOMAINS = {
    "education",
    "content",
    "marketing",
    "entertainment",
    "productivity",
    "document management",
    "personal productivity",
}

HIGH_RISK_KEYWORDS = {
    "diagnosis",
    "diagnose",
    "prescription",
    "prescribe",
    "medication",
    "surgery",
    "treatment",
    "emergency",
    "patient",
    "clinical decision",
    "life support",
    "flight control",
    "industrial control",
    "power grid",
    "safety shutdown",
}

MEDIUM_RISK_KEYWORDS = {
    "payment processing",
    "financial transaction",
    "loan approval",
    "credit score",
    "hiring decision",
    "employee termination",
    "fraud detection",
    "personal data",
    "account access",
    "customer recommendation",
}


def normalize_text(value: str) -> str:
    """Normalize user-provided text for consistent classification."""

    if not isinstance(value, str):
        raise TypeError("Domain and task must be strings.")

    return re.sub(
        r"\s+",
        " ",
        value.casefold().replace("_", " ").replace("-", " ")
    ).strip()


def contains_risk_keyword(
    task: str,
    keywords: set[str]
) -> bool:
    """Match complete words or phrases, not arbitrary substrings."""

    return any(
        re.search(
            rf"(?<!\w){re.escape(keyword)}(?!\w)",
            task
        )
        for keyword in keywords
    )


def assess_criticality(domain: str, task: str) -> dict:
    """
    Assess automation criticality using domain and task indicators.

    Priority:
    1. High-risk task indicators
    2. High-risk domains
    3. Medium-risk task indicators
    4. Medium-risk domains
    5. Explicit low-risk domains
    6. Unknown domains default to MEDIUM
    """

    domain = normalize_text(domain)
    task = normalize_text(task)

    if not domain or not task:
        raise ValueError("Domain and task cannot be empty.")

    high_task_risk = contains_risk_keyword(
        task,
        HIGH_RISK_KEYWORDS
    )

    high_domain_risk = domain in HIGH_RISK_DOMAINS

    medium_task_risk = contains_risk_keyword(
        task,
        MEDIUM_RISK_KEYWORDS
    )

    medium_domain_risk = domain in MEDIUM_RISK_DOMAINS

    if high_task_risk or high_domain_risk:
        criticality = "HIGH"

    elif medium_task_risk or medium_domain_risk:
        criticality = "MEDIUM"

    elif domain in LOW_RISK_DOMAINS:
        criticality = "LOW"

    else:
        # Unknown domains must not automatically be considered safe.
        criticality = "MEDIUM"

    configurations = {
        "HIGH": {
            "human_approval": True,
            "automation_level": (
                "Human-supervised decision support"
            ),
        },
        "MEDIUM": {
            "human_approval": True,
            "automation_level": "Supervised automation",
        },
        "LOW": {
            "human_approval": False,
            "automation_level": "Automated with monitoring",
        },
    }

    return {
        "criticality": criticality,
        **configurations[criticality],
    }
