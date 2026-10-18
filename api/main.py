"""AVM prediction API.

Run: uvicorn api.main:app --reload
Docs: http://127.0.0.1:8000/docs
"""

import joblib
from fastapi import FastAPI

from src.config import MODEL_PATH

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
