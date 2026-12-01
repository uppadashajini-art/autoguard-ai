
import pytest

from app.risk_engine import (
    assess_criticality,
    normalize_text,
    contains_risk_keyword,
)


def test_medical_domain_is_high():
    result = assess_criticality(
        "medical",
        "Automate appointment scheduling"
    )

    assert result["criticality"] == "HIGH"
    assert result["human_approval"] is True


def test_ecommerce_domain_is_medium():
    result = assess_criticality(
        "ecommerce",
        "Automate product recommendations"
    )

    assert result["criticality"] == "MEDIUM"
    assert result["human_approval"] is True


def test_education_domain_is_low():
    result = assess_criticality(
        "education",
        "Automate document formatting"
    )

    assert result["criticality"] == "LOW"
    assert result["human_approval"] is False


def test_unknown_domain_defaults_to_medium():
    result = assess_criticality(
        "unknown_domain",
        "Automate routine operations"
    )

    assert result["criticality"] == "MEDIUM"


def test_high_risk_keyword_overrides_low_domain():
    result = assess_criticality(
        "education",
        "Automate patient diagnosis"
    )

    assert result["criticality"] == "HIGH"


def test_medium_risk_keyword_overrides_low_domain():
    result = assess_criticality(
        "education",
        "Automate payment processing"
    )

    assert result["criticality"] == "MEDIUM"


def test_normalize_text():
    result = normalize_text("  Customer_Support  ")

    assert result == "customer support"


def test_empty_domain_is_rejected():
    with pytest.raises(ValueError):
        assess_criticality("", "Automate documents")


def test_empty_task_is_rejected():
    with pytest.raises(ValueError):
        assess_criticality("education", "")


def test_non_string_input_is_rejected():
    with pytest.raises(TypeError):
        normalize_text(123)


def test_keyword_matching_avoids_substrings():
    assert contains_risk_keyword(
        "patient diagnosis",
        {"diagnosis"}
    )

    assert not contains_risk_keyword(
        "diagnostically",
        {"diagnosis"}
    )


def test_high_risk_requires_human_approval():
    result = assess_criticality(
        "healthcare",
        "Automate patient treatment"
    )

    assert result["human_approval"] is True
    assert result["automation_level"] == (
        "Human-supervised decision support"
    )
