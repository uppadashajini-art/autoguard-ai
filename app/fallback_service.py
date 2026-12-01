
from app.schemas import (
    TaskAnalysis,
    TechnologyComparisonContent,
    CriticalityComparison,
    ComparisonPoint,
)


def generate_fallback_analysis(task, domain, criticality):
    """
    Generate a deterministic risk recommendation when Gemini
    is unavailable.

    This is a rule-based fallback, not an AI-generated assessment.
    """

    domain_label = domain.strip()
    task_label = task.strip()

    if criticality == "HIGH":
        feasibility = (
            f"Automation of this {domain_label} task may support "
            "qualified professionals, but must not independently "
            "make safety-critical decisions."
        )

        human_oversight = (
            "A qualified human professional must review and approve "
            "all consequential decisions. Automation must not replace "
            "professional judgment or emergency procedures."
        )

        risks = [
            "Incorrect automated decisions may cause serious harm.",
            "Incomplete or inaccurate input data may affect results.",
            "Sensitive information may be exposed or misused.",
            "System failures may interrupt critical operations.",
            "Automation bias may cause users to over-trust outputs.",
        ]

        mitigations = [
            "Require qualified human approval for consequential decisions.",
            "Validate inputs and outputs before operational use.",
            "Apply strict access controls and data protection.",
            "Maintain monitoring, audit logs, and incident procedures.",
            "Provide a safe manual override and escalation process.",
        ]

    elif criticality == "MEDIUM":
        feasibility = (
            f"The {domain_label} task may be suitable for supervised "
            "automation, subject to testing, monitoring, and review."
        )

        human_oversight = (
            "A responsible human operator should review exceptions, "
            "high-impact outcomes, and decisions that exceed defined "
            "automation limits."
        )

        risks = [
            "Incorrect recommendations may affect customers or operations.",
            "Biased or incomplete data may produce unfair outcomes.",
            "Sensitive business or personal data may be exposed.",
            "System outages may interrupt important workflows.",
            "Users may rely on automated results without verification.",
        ]

        mitigations = [
            "Require human review for exceptions and consequential outcomes.",
            "Test outputs against representative and diverse data.",
            "Apply appropriate privacy and access controls.",
            "Monitor system performance and maintain recovery procedures.",
            "Document limitations and provide a manual review process.",
        ]

    else:
        feasibility = (
            f"The {domain_label} task appears suitable for low-risk "
            "automation, provided that outputs are monitored and "
            "users can correct mistakes."
        )

        human_oversight = (
            "Routine outputs may be automated with periodic checks. "
            "Provide a way for users to report errors and request "
            "manual correction."
        )

        risks = [
            "The system may produce inaccurate or incomplete outputs.",
            "Input data may contain errors or outdated information.",
            "Unexpected system failures may interrupt the workflow.",
            "Users may misunderstand automated recommendations.",
            "Unauthorized access may expose task-related information.",
        ]

        mitigations = [
            "Validate inputs and sample outputs periodically.",
            "Keep source data accurate and up to date.",
            "Monitor availability and maintain recovery procedures.",
            "Explain system limitations to users.",
            "Use appropriate authentication and access controls.",
        ]

    pros = [
        "Can reduce repetitive manual work.",
        "Can improve consistency across routine tasks.",
        "Can increase processing speed for suitable workloads.",
        "Can support scalable handling of routine operations.",
        "Can free people to focus on complex decisions.",
    ]

    cons = [
        "May produce incorrect results.",
        "Requires setup, testing, and ongoing maintenance.",
        "May depend on the quality of available input data.",
        "Can introduce privacy and security concerns.",
        "May require human review and exception handling.",
    ]

    return TaskAnalysis(
        feasibility=feasibility,
        pros=pros,
        cons=cons,
        risks=risks,
        mitigations=mitigations,
        human_oversight=human_oversight,
    )


def _build_comparison_category(level):
    """Build five deterministic comparison dimensions."""

    dimensions = [
        (
            "Practical maturity",
            "Widely used for many production automation tasks.",
            "Practical applications remain limited and specialized.",
            "AI is generally more practical for current deployments.",
        ),
        (
            "Computational approach",
            "Uses classical computing and learned models.",
            "Uses quantum states and quantum operations.",
            "The suitable approach depends on the problem.",
        ),
        (
            "Hardware requirements",
            "Can run on commonly available computing hardware.",
            "Often requires specialized quantum hardware and controls.",
            "Classical AI has much broader hardware availability.",
        ),
        (
            "Reliability",
            "Can be tested and monitored using established methods.",
            "Quantum hardware can be affected by noise and errors.",
            "Production reliability must be demonstrated for each use case.",
        ),
        (
            "Deployment readiness",
            "Can be integrated into many existing workflows.",
            "Many proposed applications remain research-oriented.",
            "AI is usually the more deployable option today.",
        ),
    ]

    comparisons = [
        ComparisonPoint(
            dimension=dimension,
            ai=ai_text,
            quantum=quantum_text,
            practical_verdict=verdict,
        )
        for dimension, ai_text, quantum_text, verdict in dimensions
    ]

    risks_by_level = {
        "LOW": [
            "Incorrect automated outputs.",
            "Poor-quality or outdated input data.",
            "Privacy exposure.",
            "Unexpected service interruptions.",
            "Over-reliance on automated recommendations.",
        ],
        "MEDIUM": [
            "Incorrect recommendations may affect business outcomes.",
            "Bias may create unfair customer or operational decisions.",
            "Sensitive information may be exposed.",
            "Model or infrastructure failures may disrupt workflows.",
            "Insufficient human review may allow errors to persist.",
        ],
        "HIGH": [
            "Incorrect outputs may contribute to serious harm.",
            "Unvalidated systems may be unsuitable for safety-critical use.",
            "Sensitive information may be exposed.",
            "System failures may interrupt critical operations.",
            "Over-reliance may weaken qualified human decision-making.",
        ],
    }

    recommendations = {
        "LOW": (
            "Prefer established AI systems for routine automation. "
            "Evaluate experimental quantum approaches only where a "
            "specific computational advantage can be demonstrated."
        ),
        "MEDIUM": (
            "Use tested AI systems with monitoring, privacy safeguards, "
            "and human review of consequential outcomes. Consider quantum "
            "methods only after measurable problem-specific validation."
        ),
        "HIGH": (
            "Use validated systems with qualified human supervision, "
            "strict safety controls, and formal verification. Do not "
            "replace established safety-critical systems with experimental "
            "quantum technology."
        ),
    }

    feasibility = {
        "LOW": (
            "Routine tasks are generally suitable for conventional "
            "automation. AI is more deployable today; quantum methods "
            "remain specialized."
        ),
        "MEDIUM": (
            "Supervised automation may be appropriate after validation. "
            "AI is generally more mature, while quantum advantage must "
            "be demonstrated for the specific problem."
        ),
        "HIGH": (
            "Automation should be restricted to validated decision-support "
            "functions with qualified human oversight. Experimental "
            "quantum systems should not control safety-critical decisions."
        ),
    }

    return CriticalityComparison(
        feasibility=feasibility[level],
        comparisons=comparisons,
        risks=risks_by_level[level],
        recommendation=recommendations[level],
    )


def generate_fallback_comparison(task):
    """
    Generate a deterministic AI-versus-Quantum comparison.

    The supplied task is accepted for interface compatibility.
    This generic fallback does not claim to have analyzed task-specific
    technical requirements.
    """

    return TechnologyComparisonContent(
        low_criticality=_build_comparison_category("LOW"),
        medium_criticality=_build_comparison_category("MEDIUM"),
        high_criticality=_build_comparison_category("HIGH"),
        overall_conclusion=(
            "This is a general rule-based comparison, not a "
            "task-specific AI analysis. Conventional AI is currently "
            "more practical for most everyday automation. Quantum "
            "computing remains specialized, and any claimed advantage "
            "must be demonstrated for the particular problem."
        ),
    )
