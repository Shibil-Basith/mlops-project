# 🩺 Diabetes Prediction Model – Your First MLOps Project (FastAPI + Docker + K8s)

## Pulse Dashboard

A responsive dashboard is served by FastAPI at the root route. It provides a prediction form, API health status, model configuration, and recent prediction history for the current browser session.

### Run the project

Train the model first to generate `diabetes_model.pkl`:

```bash
python train.py
```

Install dependencies and start the API:

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Open `http://localhost:8000` for the Pulse dashboard and `http://localhost:8000/docs` for Swagger documentation.

The dashboard checks `GET /health` and submits predictions to `POST /predict`. It is served from the same origin, so no separate frontend server or CORS configuration is needed. The existing Dockerfile copies the dashboard directory into the image; ensure `diabetes_model.pkl` exists in the Docker build context before building.

> **Important:** This is an educational demonstration. Predictions are not medical diagnoses and must not be used for clinical decisions. The dashboard does not invent accuracy, confidence, latency, or live infrastructure metrics that the API does not provide.
