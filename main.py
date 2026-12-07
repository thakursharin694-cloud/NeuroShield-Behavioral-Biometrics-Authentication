import joblib, pandas as pd
from feature import extract, FEATURES
model = joblib.load("../ML/model.pkl")

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "NeuroShield backend is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/log-event")
async def log_event(request: Request):
    data = await request.json()

    with open("events.json","a") as f:
        f.write(json.dumps(data) +  "\n")
    print("Received event:", data)   
    return {"status": "received"}

@app.post("/predict")
async def predict(request: Request):
    events = (await request.json())["events"]
    X = pd.DataFrame([extract(events)])[FEATURES]
    risk = -float(model.decision_function(X)[0])
    return {"risk": risk, "locked": risk > 0}