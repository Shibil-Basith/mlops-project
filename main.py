from pathlib import Path

import joblib
import numpy as np
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "diabetes_model.pkl"
DASHBOARD_PATH = BASE_DIR / "dashboard" / "index.html"

app = FastAPI(
    title="Diabetes Prediction API",
    description="A simple ML inference service with an integrated dashboard.",
    version="1.1.0",
)

# Keep the model loaded once when the API process starts.
model = joblib.load(MODEL_PATH)


class DiabetesInput(BaseModel):
    Pregnancies: int = Field(ge=0, le=20)
    Glucose: float = Field(ge=0, le=300)
    BloodPressure: float = Field(ge=0, le=200)
    BMI: float = Field(ge=0, le=100)
    Age: int = Field(ge=1, le=120)


@app.get("/", include_in_schema=False)
def dashboard():
    """Serve the web dashboard from the same origin as the prediction API."""
    return FileResponse(DASHBOARD_PATH)


@app.get("/health", tags=["Operations"])
def health():
    """Lightweight health endpoint used by the dashboard and orchestrators."""
    return {
        "status": "ok",
        "message": "Diabetes Prediction API is live",
        "model_loaded": model is not None,
    }


@app.post("/predict", tags=["Inference"])
def predict(data: DiabetesInput):
    input_data = np.array(
        [[
            data.Pregnancies,
            data.Glucose,
            data.BloodPressure,
            data.BMI,
            data.Age,
        ]]
    )
    prediction = model.predict(input_data)[0]
    return {"diabetic": bool(prediction)}
