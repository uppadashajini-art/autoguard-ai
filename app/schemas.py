
from pydantic import BaseModel, Field


class TaskAnalysis(BaseModel):

    feasibility: str

    pros: list[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five advantages"
    )

    cons: list[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five disadvantages"
    )

    risks: list[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five potential risks"
    )

    mitigations: list[str] = Field(
        min_length=5,
        max_length=5,
        description="Exactly five risk mitigation strategies"
    )

    human_oversight: str


class AnalysisRequest(BaseModel):
    task: str = Field(min_length=5, max_length=1000)
    domain: str = Field(min_length=2, max_length=100)
    technology: str = Field(default="AI", max_length=50)


class AnalysisResponse(BaseModel):
    criticality: str
    human_approval: bool
    automation_level: str
    recommendation: TaskAnalysis
class TechnologyComparisonRequest(BaseModel):
    task: str = Field(
        min_length=5,
        max_length=1000
    )


class ComparisonPoint(BaseModel):
    dimension: str
    ai: str
    quantum: str
    practical_verdict: str


class CriticalityComparison(BaseModel):

    feasibility: str

    comparisons: list[ComparisonPoint] = Field(
        min_length=5,
        max_length=5
    )

    risks: list[str] = Field(
        min_length=5,
        max_length=5
    )

    recommendation: str


class TechnologyComparisonResponse(BaseModel):

    low_criticality: CriticalityComparison

    medium_criticality: CriticalityComparison

    high_criticality: CriticalityComparison

    overall_conclusion: str
