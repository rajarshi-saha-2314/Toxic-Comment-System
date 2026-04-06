from fastapi import FastAPI, HTTPException

from app.schemas import PredictionRequest, PredictionResponse, HealthResponse
from app.inference import predict_toxicity

app = FastAPI(
    title="ToxiGuard API",
    description="REST API for real-time toxic comment detection",
    version="1.0.0"
)


@app.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="ok")


@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    try:
        result = predict_toxicity(request.text)
        return PredictionResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))