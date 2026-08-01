from pydantic import BaseModel, Field
from typing import List

class ResumeAnalysis(BaseModel):

    resume_score: int = Field(
        description = "Resume Score out of 100"
    )

    matching_skills: List[str] = Field(
        description = "List of matching skills"
    )

    missing_skills: List[str] = Field(
        description = "List of missing skills"
    )

    recommendation: str = Field(
        description = "Final Recommendation"
    )