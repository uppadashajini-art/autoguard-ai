from typing import Annotated

from pydantic import Field

from app.schemas.common import (
    BaseSchema,
    InputText,
    OutputText,
    ListItem,
    AnalysisSource,
)


class TechnologyComparisonRequest(BaseSchema):
    task: InputText


class ComparisonPoint(BaseSchema):
    dimension: Annotated[
        str,
        Field(min_length=3, max_length=150)
    ]

    ai: OutputText
    quantum: OutputText
    practical_verdict: OutputText


class CriticalityComparison(BaseSchema):
    feasibility: OutputText

    comparisons: list[ComparisonPoint] = Field(
        min_length=5,
        max_length=5
    )

    risks: list[ListItem] = Field(
        min_length=5,
        max_length=5
    )

    recommendation: OutputText


class TechnologyComparisonContent(BaseSchema):
    low_criticality: CriticalityComparison
    medium_criticality: CriticalityComparison
    high_criticality: CriticalityComparison
    overall_conclusion: OutputText


class TechnologyComparisonResponse(TechnologyComparisonContent):
    analysis_source: AnalysisSource = "gemini"
    fallback_used: bool = False
