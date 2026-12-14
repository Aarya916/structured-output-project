from pydantic import BaseModel, Field, ConfigDict


class StudentData(BaseModel):

    model_config = ConfigDict(extra="forbid", strict=True)

    name: str = Field(description="Full name of the student")

    degree: str = Field(description="Student's degree or qualification")

    skills: list[str] = Field(description="List of technical skills")

    experience_years: int = Field(
        ge=0,
        description="Years of experience. Must be a non-negative integer."
    )