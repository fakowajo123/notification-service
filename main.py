# notification-service/main.py
from fastapi import FastAPI, status
from pydantic import BaseModel
from typing import Literal

app = FastAPI(title="Notification Service")

# Model for incoming data from the incident-service
class NotificationPayload(BaseModel):
    message: str
    severity: Literal["Critical", "High", "Medium", "Low"]
    source_service: str
    incident_id: int | None = None


# POST /notify: Endpoint for receiving notifications
@app.post("/notify", status_code=status.HTTP_202_ACCEPTED)
async def handle_notification(payload: NotificationPayload):
    """
    Receives a notification payload and logs it.
    The status 202 (Accepted) is used because sending the message
    is often a background task that happens *after* the request is received.
    """
    print("--- NOTIFICATION RECEIVED ---")
    print(f"Source: {payload.source_service} (Incident ID: {payload.incident_id})")
    print(f"Severity: {payload.severity}")
    
    # Mocking the Slack/external call here
    if payload.severity in ["Critical", "High"]:
        print(f"🔔 ALERT: Sending HIGH-PRIORITY alert to Console/Mock Slack: {payload.message}")
    else:
        print(f"📝 INFO: Logging notification: {payload.message}")

    print("-----------------------------")
    return {"status": "accepted", "detail": "Notification queued for delivery"}

# Basic Health Check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
