
import pytest

from pydantic import ValidationError

from app.schemas import (
    ComparisonPoint,
    CriticalityComparison,
    TechnologyComparisonResponse
)


def create_category():

    comparisons = [
        ComparisonPoint(
            dimension=f"Dimension {i}",
            ai="AI capability",
            quantum="Quantum capability",
            practical_verdict="AI is more practical today"
        )
        for i in range(5)
    ]

    return CriticalityComparison(
        feasibility="AI is currently more practical",
        comparisons=comparisons,
        risks=[
            "Privacy risk",
            "Security risk",
            "Bias risk",
            "Reliability risk",
            "Implementation risk"
        ],
        recommendation="Use AI with appropriate safeguards"
    )


def test_comparison_requires_five_points():

    category = create_category()

    assert len(category.comparisons) == 5
    assert len(category.risks) == 5


def test_comparison_rejects_four_points():

    category = create_category()

    with pytest.raises(ValidationError):

        CriticalityComparison(
            feasibility=category.feasibility,
            comparisons=category.comparisons[:4],
            risks=category.risks,
            recommendation=category.recommendation
        )


def test_complete_technology_comparison():

    result = TechnologyComparisonResponse(
        low_criticality=create_category(),
        medium_criticality=create_category(),
        high_criticality=create_category(),
        overall_conclusion="AI is more practical today."
    )

    assert len(result.low_criticality.comparisons) == 5
    assert len(result.medium_criticality.comparisons) == 5
    assert len(result.high_criticality.comparisons) == 5
