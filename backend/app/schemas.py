from pydantic import BaseModel, Field


class PredictionRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Input comment text")


class PredictionResponse(BaseModel):
    label: str
    confidence: float


class HealthResponse(BaseModel):
    status: str