from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    status: str = Field(description="Process liveness status")
    project: str
    environment: str
