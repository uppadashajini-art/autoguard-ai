from typing import Annotated

from pydantic import Field

from app.schemas.common import (
    BaseSchema,
    InputText,
    OutputText,
    ListItem,
    CriticalityLevel,
    AnalysisSource,
)


class TaskAnalysis(BaseSchema):
    feasibility: OutputText
    pros: list[ListItem] = Field(min_length=5, max_length=5)
    cons: list[ListItem] = Field(min_length=5, max_length=5)
    risks: list[ListItem] = Field(min_length=5, max_length=5)
    mitigations: list[ListItem] = Field(min_length=5, max_length=5)
    human_oversight: OutputText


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


class AnalysisResponse(BaseSchema):
    criticality: CriticalityLevel
    human_approval: bool

    automation_level: Annotated[
        str,
        Field(min_length=3, max_length=100)
    ]

    recommendation: TaskAnalysis
    analysis_source: AnalysisSource = "gemini"
    fallback_used: bool = False
