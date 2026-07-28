from fastapi import FastAPI
from pydantic import BaseModel
import pickle
import os

app = FastAPI(title="ML Model API")

class PredictRequest(BaseModel):
    x: float

@app.get("/")
def read_root():
    return {"message": "ML Model is up!"}

@app.post("/predict")
def predict(request: PredictRequest):
    model_path = os.path.join("models", "model.pkl")
    if not os.path.exists(model_path):
        return {"error": "Model file not found. Train the model first."}
    with open(model_path, "rb") as f:
        model = pickle.load(f)
    prediction = model.predict([[request.x]])
    return {"input": request.x, "prediction": float(prediction[0])}

