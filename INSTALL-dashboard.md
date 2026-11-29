# Apply the Pulse dashboard integration

The dashboard is served directly by FastAPI from `dashboard/index.html`.

1. Train the model: `python train.py`
2. Install dependencies: `pip install -r requirements.txt`
3. Start the API: `uvicorn main:app --host 0.0.0.0 --port 8000 --reload`
4. Open `http://localhost:8000`.

The API exposes `GET /health` and `POST /predict`. The integration keeps `train.py`, `requirements.txt`, `Dockerfile`, and `k8s-deploy.yml` unchanged. Build your Docker image only after the model artifact exists in the build context.
