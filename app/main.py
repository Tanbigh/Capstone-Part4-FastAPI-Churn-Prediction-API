from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("model.pkl")

class CustomerData(BaseModel):
    recency_days: int
    frequency_180d: int
    monetary_180d: float
    sessions_30d: int
    product_views_30d: int
    cart_adds_30d: int

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: CustomerData):

    df = pd.DataFrame([data.model_dump()])

    prob = float(model.predict_proba(df)[0][1])
    pred = int(prob >= 0.5)

    if prob >= 0.7:
        risk = "high"
    elif prob >= 0.4:
        risk = "medium"
    else:
        risk = "low"

    return {
        "churn_probability": round(prob, 4),
        "predicted_class": pred,
        "risk_level": risk,
        "risk_explanation": "Prediction generated from customer activity and engagement signals."
    }

@app.post("/batch_predict")
def batch_predict(data: list[CustomerData]):

    df = pd.DataFrame([x.model_dump() for x in data])

    probs = model.predict_proba(df)[:, 1]

    results = []

    for p in probs:
        results.append({
            "churn_probability": round(float(p), 4),
            "predicted_class": int(p >= 0.5)
        })

    return {"predictions": results}