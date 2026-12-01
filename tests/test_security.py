import pytest
from pydantic import ValidationError

from app.schemas import (
    AnalysisRequest,
    TechnologyComparisonRequest
)


def test_analysis_rejects_empty_task():
    with pytest.raises(ValidationError):
        AnalysisRequest(
            task="",
            domain="ecommerce"
        )


def test_analysis_rejects_very_long_task():
    with pytest.raises(ValidationError):
        AnalysisRequest(
            task="A" * 1001,
            domain="ecommerce"
        )


def test_analysis_rejects_missing_domain():
    with pytest.raises(ValidationError):
        AnalysisRequest(
            task="Automate product recommendations"
        )


def test_comparison_rejects_empty_task():
    with pytest.raises(ValidationError):
        TechnologyComparisonRequest(
            task=""
        )