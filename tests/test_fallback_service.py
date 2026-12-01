
from app.fallback_service import (
    generate_fallback_analysis,
    generate_fallback_comparison,
)

from app.schemas import (
    TaskAnalysis,
    TechnologyComparisonContent,
)


def test_high_risk_fallback_analysis():
    result = generate_fallback_analysis(
        "Review patient records",
        "medical",
        "HIGH",
    )

    assert isinstance(result, TaskAnalysis)
    assert len(result.pros) == 5
    assert len(result.cons) == 5
    assert len(result.risks) == 5
    assert len(result.mitigations) == 5

    assert "qualified" in result.human_oversight.lower()


def test_medium_risk_fallback_analysis():
    result = generate_fallback_analysis(
        "Process customer transactions",
        "banking",
        "MEDIUM",
    )

    assert isinstance(result, TaskAnalysis)
    assert len(result.risks) == 5


def test_low_risk_fallback_analysis():
    result = generate_fallback_analysis(
        "Summarize documents",
        "education",
        "LOW",
    )

    assert isinstance(result, TaskAnalysis)
    assert len(result.pros) == 5


def test_fallback_comparison_schema():
    result = generate_fallback_comparison(
        "Automate product recommendations"
    )

    assert isinstance(result, TechnologyComparisonContent)

    categories = [
        result.low_criticality,
        result.medium_criticality,
        result.high_criticality,
    ]

    for category in categories:
        assert len(category.comparisons) == 5
        assert len(category.risks) == 5


def test_fallback_comparison_is_explicitly_generic():
    result = generate_fallback_comparison(
        "Automate product recommendations"
    )

    assert "rule-based comparison" in (
        result.overall_conclusion.lower()
    )
