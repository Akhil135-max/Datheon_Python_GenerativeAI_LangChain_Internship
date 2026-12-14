from pydantic import BaseModel, ConfigDict, Field


class WorkExperience(BaseModel):
    model_config = ConfigDict(extra="forbid")

    company: str | None
    job_title: str | None
    start_date: str | None
    end_date: str | None
    description: str


class Education(BaseModel):
    model_config = ConfigDict(extra="forbid")

    institution: str | None
    degree: str | None
    field_of_study: str | None
    graduation_year: str | None


class Resume(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: str | None
    email: str | None
    phone: str | None
    location: str | None
    professional_summary: str | None
    total_years_experience: float | None = Field(ge=0)
    skills: list[str]
    work_experience: list[WorkExperience]
    education: list[Education]
