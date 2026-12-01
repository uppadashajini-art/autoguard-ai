
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


# Reusable validation types

InputText = Annotated[
    str,
    Field(min_length=3, max_length=1000)
]

OutputText = Annotated[
    str,
    Field(min_length=3, max_length=2000)
]

ListItem = Annotated[
    str,
    Field(min_length=3, max_length=500)
]

CriticalityLevel = Literal["LOW", "MEDIUM", "HIGH"]

AnalysisSource = Literal["gemini", "rule_based"]


# Common schema configuration

class BaseSchema(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        validate_default=True
    )


# Task analysis response

class TaskAnalysis(BaseSchema):

    feasibility: OutputText

    pros: list[ListItem] = Field(
        min_length=5,
        max_length=5
    )

    cons: list[ListItem] = Field(
        min_length=5,
        max_length=5
    )

    risks: list[ListItem] = Field(
        min_length=5,
        max_length=5
    )

    mitigations: list[ListItem] = Field(
        min_length=5,
        max_length=5
    )

    human_oversight: OutputText


# Analysis request

class AnalysisRequest(BaseSchema):

    task: InputText

    domain: Annotated[
        str,
        Field(min_length=2, max_length=100)
    ]

    technology: Annotated[
        str,
        Field(min_length=2, max_length=50)
    ] = "AI"


# Analysis API response

class AnalysisResponse(BaseSchema):

    criticality: CriticalityLevel

    human_approval: bool

    automation_level: Annotated[
        str,
        Field(min_length=3, max_length=100)
    ]

    recommendation: TaskAnalysis

    # Metadata describing the result source

    analysis_source: AnalysisSource = "gemini"

    fallback_used: bool = False


# Technology comparison request

class TechnologyComparisonRequest(BaseSchema):

    task: InputText


# Individual comparison point

class ComparisonPoint(BaseSchema):

    dimension: Annotated[
        str,
        Field(min_length=3, max_length=150)
    ]

    ai: OutputText

    quantum: OutputText

    practical_verdict: OutputText


# Individual criticality comparison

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


# AI-generated comparison content.
# This schema is used by Gemini.

class TechnologyComparisonContent(BaseSchema):

    low_criticality: CriticalityComparison

    medium_criticality: CriticalityComparison

    high_criticality: CriticalityComparison

    overall_conclusion: OutputText


# Complete API response.
# Metadata is added by our backend, not Gemini.

class TechnologyComparisonResponse(
    TechnologyComparisonContent
):

    analysis_source: AnalysisSource = "gemini"

    fallback_used: bool = False
