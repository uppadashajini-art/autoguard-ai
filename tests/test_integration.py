
import pytest

from fastapi.testclient import TestClient

from app.main import app
from app import main
from app.ai_service import AIServiceError
from app.fallback_service import (
    generate_fallback_analysis,
    generate_fallback_comparison,
)


client = TestClient(app)


ANALYSIS_PAYLOAD = {
    "task": "Automate product recommendations",
    "domain": "ecommerce",
    "technology": "AI",
}


COMPARISON_PAYLOAD = {
    "task": "Automate product recommendations",
}


# --------------------------------------------------
# HEALTH AND HOME ENDPOINTS
# --------------------------------------------------

def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Running"


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# --------------------------------------------------
# ANALYSIS ENDPOINT
# --------------------------------------------------

def test_analysis_endpoint_success(monkeypatch):

    monkeypatch.setattr(
        main,
        "generate_analysis",
        lambda task, domain, criticality:
            generate_fallback_analysis(
                task, domain, criticality
            ),
    )

    response = client.post(
        "/analyze",
        json=ANALYSIS_PAYLOAD,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["criticality"] == "MEDIUM"
    assert data["human_approval"] is True
    assert data["analysis_source"] == "gemini"
    assert data["fallback_used"] is False

    assert len(data["recommendation"]["pros"]) == 5
    assert len(data["recommendation"]["risks"]) == 5


def test_analysis_uses_fallback_when_gemini_fails(monkeypatch):

    def fail_gemini(*args, **kwargs):
        raise AIServiceError("Simulated Gemini failure")

    monkeypatch.setattr(
        main,
        "generate_analysis",
        fail_gemini,
    )

    response = client.post(
        "/analyze",
        json=ANALYSIS_PAYLOAD,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["analysis_source"] == "rule_based"
    assert data["fallback_used"] is True
    assert data["criticality"] == "MEDIUM"


def test_analysis_rejects_unsupported_technology():

    payload = {
        **ANALYSIS_PAYLOAD,
        "technology": "Quantum",
    }

    response = client.post(
        "/analyze",
        json=payload,
    )

    assert response.status_code == 400


def test_analysis_rejects_invalid_input():

    response = client.post(
        "/analyze",
        json={
            "task": "",
            "domain": "ecommerce",
            "technology": "AI",
        },
    )

    assert response.status_code == 422


# --------------------------------------------------
# TECHNOLOGY COMPARISON ENDPOINT
# --------------------------------------------------

def test_comparison_endpoint_success(monkeypatch):

    monkeypatch.setattr(
        main,
        "generate_technology_comparison",
        lambda task: generate_fallback_comparison(task),
    )

    response = client.post(
        "/compare-technology",
        json=COMPARISON_PAYLOAD,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["analysis_source"] == "gemini"
    assert data["fallback_used"] is False

    assert len(data["low_criticality"]["comparisons"]) == 5
    assert len(data["medium_criticality"]["comparisons"]) == 5
    assert len(data["high_criticality"]["comparisons"]) == 5


def test_comparison_uses_fallback_when_gemini_fails(monkeypatch):

    def fail_gemini(*args, **kwargs):
        raise AIServiceError("Simulated Gemini failure")

    monkeypatch.setattr(
        main,
        "generate_technology_comparison",
        fail_gemini,
    )

    response = client.post(
        "/compare-technology",
        json=COMPARISON_PAYLOAD,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["analysis_source"] == "rule_based"
    assert data["fallback_used"] is True

    assert len(data["high_criticality"]["risks"]) == 5


def test_comparison_rejects_invalid_input():

    response = client.post(
        "/compare-technology",
        json={"task": ""},
    )

    assert response.status_code == 422


# --------------------------------------------------
# ERROR HANDLING
# --------------------------------------------------

def test_analysis_returns_503_on_unexpected_error(monkeypatch):

    def unexpected_failure(*args, **kwargs):
        raise RuntimeError("Internal test failure")

    monkeypatch.setattr(
        main,
        "generate_analysis",
        unexpected_failure,
    )

    response = client.post(
        "/analyze",
        json=ANALYSIS_PAYLOAD,
    )

    assert response.status_code == 503

    assert response.json()["detail"] == (
        "Analysis service temporarily unavailable."
    )


def test_comparison_returns_503_on_unexpected_error(monkeypatch):

    def unexpected_failure(*args, **kwargs):
        raise RuntimeError("Internal test failure")

    monkeypatch.setattr(
        main,
        "generate_technology_comparison",
        unexpected_failure,
    )

    response = client.post(
        "/compare-technology",
        json=COMPARISON_PAYLOAD,
    )

    assert response.status_code == 503

    assert response.json()["detail"] == (
        "Comparison service temporarily unavailable."
    )
