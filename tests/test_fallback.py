
import pytest

from app.fallback_service import (
    generate_fallback_analysis,
    generate_fallback_comparison,
)


@pytest.mark.parametrize(
    "criticality",
    ["HIGH", "MEDIUM", "LOW"]
)
def test_fallback_analysis_returns_valid_result(criticality):

    result = generate_fallback_analysis(
        task="Automate product recommendations",
        domain="ecommerce",
        criticality=criticality,
    )

    assert result.feasibility
    assert result.human_oversight

    assert len(result.pros) == 5
    assert len(result.cons) == 5
    assert len(result.risks) == 5
    assert len(result.mitigations) == 5


def test_high_risk_fallback_requires_professional_oversight():

    result = generate_fallback_analysis(
        task="Automate patient diagnosis",
        domain="medical",
        criticality="HIGH",
    )

    assert "qualified human" in result.human_oversight.lower()
    assert "serious harm" in result.risks[0].lower()


def test_medium_risk_fallback_requires_human_review():

    result = generate_fallback_analysis(
        task="Automate payment processing",
        domain="banking",
        criticality="MEDIUM",
    )

    assert "human" in result.human_oversight.lower()


def test_low_risk_fallback_supports_monitoring():

    result = generate_fallback_analysis(
        task="Automate document formatting",
        domain="education",
        criticality="LOW",
    )

    assert "periodic" in result.human_oversight.lower()


def test_fallback_comparison_contains_three_categories():

    result = generate_fallback_comparison(
        "Automate product recommendations"
    )

    assert result.low_criticality is not None
    assert result.medium_criticality is not None
    assert result.high_criticality is not None


@pytest.mark.parametrize(
    "category_name",
    [
        "low_criticality",
        "medium_criticality",
        "high_criticality",
    ]
)
def test_comparison_has_five_dimensions(category_name):

    result = generate_fallback_comparison(
        "Automate product recommendations"
    )

    category = getattr(result, category_name)

    assert len(category.comparisons) == 5


@pytest.mark.parametrize(
    "category_name",
    [
        "low_criticality",
        "medium_criticality",
        "high_criticality",
    ]
)
def test_comparison_has_five_risks(category_name):

    result = generate_fallback_comparison(
        "Automate product recommendations"
    )

    category = getattr(result, category_name)

    assert len(category.risks) == 5


def test_comparison_dimensions_have_required_fields():

    result = generate_fallback_comparison("Test automation")

    for category in [
        result.low_criticality,
        result.medium_criticality,
        result.high_criticality,
    ]:

        for comparison in category.comparisons:

            assert comparison.dimension
            assert comparison.ai
            assert comparison.quantum
            assert comparison.practical_verdict


def test_comparison_has_recommendations():

    result = generate_fallback_comparison("Test automation")

    for category in [
        result.low_criticality,
        result.medium_criticality,
        result.high_criticality,
    ]:

        assert category.feasibility
        assert category.recommendation


def test_comparison_has_overall_conclusion():

    result = generate_fallback_comparison("Test automation")

    assert result.overall_conclusion
    assert "rule-based" in result.overall_conclusion.lower()
