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

from pydantic import BaseModel
from app.database import connect

class Event(BaseModel):
    message: str

@app.post("/events")
def add_event(event: Event):
    with connect() as conn:
        conn.execute("INSERT INTO events (message) VALUES (%s)", (event.message,))
    return {"saved": event.message}

@app.get("/events")
def list_events():
    with connect() as conn:
        rows = conn.execute(
            "SELECT id, message, created_at FROM events ORDER BY id DESC LIMIT 20"
        ).fetchall()
    return [{"id": r[0], "message": r[1], "date": r[2]} for r in rows]

from pathlib import Path
from fastapi.responses import FileResponse

@app.get("/dashboard")
def dashboard():
    return FileResponse(Path(__file__).parent / "dashboard.html")
