# Churn Scoring API

## Setup

pip install -r requirements.txt

## Run

uvicorn app.main:app --reload

## Endpoints

GET /health

POST /predict

POST /batch_predict

## Test

pytest

## Sample Response

{
 "churn_probability": 0.78,
 "predicted_class": 1,
 "risk_level": "high"
}