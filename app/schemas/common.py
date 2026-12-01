from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


InputText = Annotated[str, Field(min_length=3, max_length=1000)]
OutputText = Annotated[str, Field(min_length=3, max_length=2000)]
ListItem = Annotated[str, Field(min_length=3, max_length=500)]

CriticalityLevel = Literal["LOW", "MEDIUM", "HIGH"]
AnalysisSource = Literal["gemini", "rule_based"]


class BaseSchema(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        validate_default=True
    )
