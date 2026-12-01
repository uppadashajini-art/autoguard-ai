
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.schemas import TaskAnalysis, TechnologyComparisonContent


client = TestClient(app)


def create_analysis():

    return TaskAnalysis(
        feasibility="Suitable for supervised automation.",
        pros=[f"Advantage number {i}" for i in range(1, 6)],
        cons=[f"Disadvantage number {i}" for i in range(1, 6)],
        risks=[f"Risk number {i}" for i in range(1, 6)],
        mitigations=[
            f"Mitigation number {i}" for i in range(1, 6)
        ],
        human_oversight="Human review is recommended."
    )


def create_category():

    from app.schemas import CriticalityComparison, ComparisonPoint

    return CriticalityComparison(
        feasibility="AI is currently more practical.",
        comparisons=[
            ComparisonPoint(
                dimension=f"Dimension {i}",
                ai="Practical AI capability",
                quantum="Emerging quantum capability",
                practical_verdict="AI is more practical today"
            )
            for i in range(1, 6)
        ],
        risks=[
            f"Risk number {i}" for i in range(1, 6)
        ],
        recommendation="Use AI with appropriate safeguards."
    )


def create_comparison():

    return TechnologyComparisonContent(
        low_criticality=create_category(),
        medium_criticality=create_category(),
        high_criticality=create_category(),
        overall_conclusion="AI is currently more practical."
    )


def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_analyze_endpoint():

    with patch(
        "app.main.generate_analysis",
        return_value=create_analysis()
    ):

        response = client.post(
            "/analyze",
            json={
                "task": "Recommend products to customers",
                "domain": "ecommerce",
                "technology": "AI"
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert data["criticality"] == "MEDIUM"
    assert data["human_approval"] is True
    assert data["analysis_source"] == "gemini"
    assert data["fallback_used"] is False


def test_analyze_rejects_unsupported_technology():

    response = client.post(
        "/analyze",
        json={
            "task": "Recommend products",
            "domain": "ecommerce",
            "technology": "quantum"
        }
    )

    assert response.status_code == 400


def test_analyze_rejects_missing_domain():

    response = client.post(
        "/analyze",
        json={
            "task": "Recommend products",
            "technology": "AI"
        }
    )

    assert response.status_code == 422


def test_analyze_handles_ai_failure():

    with patch(
        "app.main.generate_analysis",
        side_effect=RuntimeError("Provider unavailable")
    ):

        response = client.post(
            "/analyze",
            json={
                "task": "Recommend products",
                "domain": "ecommerce",
                "technology": "AI"
            }
        )

    assert response.status_code == 503


def test_comparison_endpoint():

    with patch(
        "app.main.generate_technology_comparison",
        return_value=create_comparison()
    ):

        response = client.post(
            "/compare-technology",
            json={
                "task": "Automate product recommendations"
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert data["analysis_source"] == "gemini"
    assert data["fallback_used"] is False

    assert len(
        data["low_criticality"]["comparisons"]
    ) == 5


def test_comparison_handles_ai_failure():

    with patch(
        "app.main.generate_technology_comparison",
        side_effect=RuntimeError("Provider unavailable")
    ):

        response = client.post(
            "/compare-technology",
            json={
                "task": "Automate product recommendations"
            }
        )

    assert response.status_code == 503
    

from app.ai_service import AIServiceError, AIConfigurationError


def test_analyze_uses_fallback_when_gemini_fails():

    with patch(
        "app.main.generate_analysis",
        side_effect=AIServiceError("Gemini unavailable")
    ):

        response = client.post(
            "/analyze",
            json={
                "task": "Recommend products to customers",
                "domain": "ecommerce",
                "technology": "AI"
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert data["fallback_used"] is True
    assert data["analysis_source"] == "rule_based"
    assert len(data["recommendation"]["risks"]) == 5


def test_analyze_uses_fallback_when_api_key_missing():

    with patch(
        "app.main.generate_analysis",
        side_effect=AIConfigurationError("Missing API key")
    ):

        response = client.post(
            "/analyze",
            json={
                "task": "Recommend products to customers",
                "domain": "ecommerce",
                "technology": "AI"
            }
        )

    assert response.status_code == 200
    assert response.json()["fallback_used"] is True


def test_comparison_uses_fallback_when_gemini_fails():

    with patch(
        "app.main.generate_technology_comparison",
        side_effect=AIServiceError("Gemini unavailable")
    ):

        response = client.post(
            "/compare-technology",
            json={
                "task": "Automate product recommendations"
            }
        )

    assert response.status_code == 200

    data = response.json()

    assert data["fallback_used"] is True
    assert data["analysis_source"] == "rule_based"

    assert len(
        data["low_criticality"]["comparisons"]
    ) == 5


def test_unexpected_analysis_error_does_not_use_fallback():

    with patch(
        "app.main.generate_analysis",
        side_effect=RuntimeError("Unexpected programming error")
    ):

        response = client.post(
            "/analyze",
            json={
                "task": "Recommend products",
                "domain": "ecommerce",
                "technology": "AI"
            }
        )

    assert response.status_code == 503
