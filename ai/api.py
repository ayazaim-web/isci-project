from fastapi import FastAPI
from pydantic import BaseModel

from predict import detect_anomaly

app = FastAPI(title="ISCI - Detection d'anomalies")


class Metrics(BaseModel):
    cpu: float
    memory: float


@app.post("/detect")
def detect(data: Metrics):
    return {"cpu": data.cpu, "memory": data.memory,
            "status": detect_anomaly(data.cpu, data.memory)}
