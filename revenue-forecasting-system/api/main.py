from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.predict import predict_revenue, COUNTRIES
from src.monitoring import monitor_performance
from src.logger import get_logger

app = FastAPI(title="Streaming Revenue Forecast API", version="1.0.0")
logger = get_logger()

class PredictionRequest(BaseModel):
    date: str = "2026-12-01"
    subscribers: int = Field(default=2000, gt=0)
    marketing_spend: float = Field(default=1500, ge=0)

@app.get("/")
def root():
    return {"message": "Streaming Revenue Forecast API", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict/all")
@monitor_performance
def predict_all(request: PredictionRequest):
    results = {}
    try:
        for country in COUNTRIES:
            results[country] = round(predict_revenue(
                country, request.date, request.subscribers, request.marketing_spend
            ), 2)
        logger.info("Combined prediction completed")
        return {"predictions": results, "global_total": round(sum(results.values()), 2),
                "execution_seconds": round(predict_all.last_execution_seconds or 0, 6)}
    except Exception as exc:
        logger.exception("Combined prediction failed")
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/predict/{country}")
@monitor_performance
def predict_country(country: str, request: PredictionRequest):
    if country not in COUNTRIES:
        raise HTTPException(status_code=400, detail=f"Choose from {COUNTRIES}")
    try:
        value = predict_revenue(country, request.date, request.subscribers,
                                request.marketing_spend)
        logger.info("Prediction completed for %s", country)
        return {"country": country, "predicted_revenue": round(value, 2),
                "execution_seconds": round(predict_country.last_execution_seconds or 0, 6)}
    except Exception as exc:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=400, detail=str(exc))
