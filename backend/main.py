"""Minimal support-request API. No third-party account creation or credential storage."""
from datetime import datetime, timezone
from uuid import uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field

app = FastAPI(title="Muse Account Assistant API", version="0.1.0")

# Configure explicit production origins before deployment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500", "http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

class SupportRequest(BaseModel):
    email: EmailStr
    topic: str = Field(pattern="^(setup|access|other)$")
    details: str = Field(min_length=5, max_length=1500)

# In-memory demo only. Requests disappear when the server restarts.
requests: list[dict] = []

@app.get("/health")
def health():
    return {"status": "ok", "service": "muse-account-assistant"}

@app.post("/api/requests", status_code=201)
def create_request(payload: SupportRequest):
    item = {
        "id": str(uuid4()),
        "email": str(payload.email),
        "topic": payload.topic,
        "details": payload.details,
        "status": "received",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    requests.append(item)
    return {"id": item["id"], "status": item["status"]}

@app.get("/api/requests/count")
def request_count():
    return {"count": len(requests)}
