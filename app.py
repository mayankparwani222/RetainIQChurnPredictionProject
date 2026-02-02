from fastapi import FastAPI, HTTPException
import joblib
import numpy as np
from src.config import QUERY, TRAIN_FEATURES
from src.feature_engineering import build_features
from src.data_loader import load_data_from_db

app = FastAPI(title="Smart Customer Churn Prediction API")

model = joblib.load("model/churn_model.pkl")
pipeline = joblib.load("model/pipeline.pkl")

@app.post('/predict/churn')
def predict_churn(data: dict):
    try:
        customer_id = data.get("customer_id")

        df = load_data_from_db(QUERY)
        df = df[df['customer_id'] == customer_id]

        if df.empty:
            raise HTTPException(status_code=404, detail="Customer not found")

        df = build_features(df)
        x = df[TRAIN_FEATURES]
        x_scaled = pipeline.transform(x)

        churn_prob = model.predict_proba(x_scaled)[0][1]

        if churn_prob < 0.30:
            risk = "LOW"
            action = "No action needed"
        elif churn_prob < 0.60:
            risk = "MEDIUM"
            action = "Send reminder email"
        else:
            risk = "HIGH"
            action = "Offer discount and schedule retention call"

        return {
            "customer_id": customer_id,
            "churn_probability": round(float(churn_prob), 2),
            "risk_level": risk,
            "recommended_action": action
        }
    except Exception as e:
        return {'error': str(e)}