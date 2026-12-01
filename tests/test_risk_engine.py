
from app.risk_engine import assess_criticality


def test_ecommerce_is_medium():
    result = assess_criticality(
        "ecommerce",
        "Recommend products to customers"
    )

    assert result["criticality"] == "MEDIUM"
    assert result["human_approval"] is True


def test_medical_is_high():
    result = assess_criticality(
        "medical",
        "Analyze patient information"
    )

    assert result["criticality"] == "HIGH"
    assert result["human_approval"] is True


def test_general_task_is_low():
    result = assess_criticality(
        "education",
        "Summarize a text document"
    )

    assert result["criticality"] == "LOW"

def test_medical_task_is_high():
    result = assess_criticality(
        "medical",
        "Analyze patient medical records"
    )

    assert result["criticality"] == "HIGH"
    assert result["human_approval"] is True


def test_healthcare_prescription_is_high():
    result = assess_criticality(
        "healthcare",
        "Review patient prescription"
    )

    assert result["criticality"] == "HIGH"
    assert result["human_approval"] is True
