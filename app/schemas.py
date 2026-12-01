
from pydantic import BaseModel, Field


class AnalysisRequest(BaseModel):
    task: str = Field(min_length=5, max_length=1000)
    domain: str = Field(min_length=2, max_length=100)
    technology: str = Field(default="AI", max_length=50)


class TaskAnalysis(BaseModel):
    feasibility: str = Field(description="Explain whether automation is feasible and why")

    pros: list[str] = Field(
        description="Exactly five advantages of automation"
    )

    cons: list[str] = Field(
        description="Exactly five disadvantages of automation"
    )

    risks: list[str] = Field(
        description="Five important risks of automation"
    )

    mitigations: list[str] = Field(
        description="Five practical risk mitigation strategies"
    )

    human_oversight: str = Field(
        description="Explain what human supervision is required"
    )


class AnalysisResponse(BaseModel):
    criticality: str
    human_approval: bool
    automation_level: str
    recommendation: TaskAnalysis
