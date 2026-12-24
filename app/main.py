from fastapi import FastAPI
from datetime import datetime
import platform
import os

app = FastAPI(
    title="ISCI Infrastructure API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "Intelligent Secure Cloud Infrastructure",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/system")
def system_info():
    return {
        "hostname": platform.node(),
        "system": platform.system(),
        "python": platform.python_version(),
        "environment": os.getenv("APP_ENV", "development")
    }
