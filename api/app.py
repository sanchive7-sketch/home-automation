from fastapi import FastAPI
from pydantic import BaseModel
from features.feature_engineering import build_features
from model.inference import predict
from config.settings import CONFIDENCE_THRESHOLD

app = FastAPI()

class SensorInput(BaseModel):
    power_w: float
    motion: int
    door_recent: int
    manual_override: int
    sleep_window: int
    hour: int
    temp_inside: float
    temp_outside: float
@app.get("/")
def home():
    return {
        "message": "Intent-Aware Home AI is running",
        "docs": "http://127.0.0.1:8000/docs"
    }


@app.post("/predict")
def predict_intent(data: SensorInput):
    features = build_features(data.dict())

    intent, confidence, decision = predict(features)

    return {
        "intent": intent,
        "confidence": round(confidence, 2),
        "decision": decision
    }

