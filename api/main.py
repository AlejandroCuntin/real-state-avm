"""AVM prediction API.

Run: uvicorn api.main:app --reload
Docs: http://127.0.0.1:8000/docs
"""

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from src.config import CAT_FEATURES, MODEL_PATH, NUM_FEATURES

app = FastAPI(title="Real Estate AVM", description="Predict price per square meter")

# load the model once at startup, not on every request
model = None
if MODEL_PATH.exists():
    model = joblib.load(MODEL_PATH)


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "model_loaded": model is not None,
        "model_path": str(MODEL_PATH),
    }


class ApartmentIn(BaseModel):
    meters: float = Field(..., gt=0, description="Surface in square meters")
    rooms: int = Field(..., ge=0, description="Number of rooms")
    is_opportunity: int = Field(..., ge=0, le=1, description="1 if listed as opportunity")
    barrio: str = Field(..., min_length=1, description="Neighbourhood")
    distrito_municipio: str = Field(..., min_length=1, description="District or municipality")


class PredictionOut(BaseModel):
    price_m2: float
    precio_total_estimado: float
    currency: str = "EUR"


@app.post("/predict", response_model=PredictionOut)
def predict(apt: ApartmentIn) -> PredictionOut:
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded. Run: python train.py")

    row = pd.DataFrame([[apt.meters, apt.rooms, apt.is_opportunity,
                         apt.barrio, apt.distrito_municipio]],
                       columns=NUM_FEATURES + CAT_FEATURES)

    # same one-hot as training, then align to the model's 319 columns
    X = pd.get_dummies(row, columns=CAT_FEATURES, drop_first=True)
    X = X.reindex(columns=model.feature_names_in_, fill_value=0)

    price_m2 = float(model.predict(X)[0])
    return PredictionOut(price_m2=round(price_m2, 2),
                         precio_total_estimado=round(price_m2 * apt.meters, 2))
