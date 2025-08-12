from fastapi import APIRouter
import requests
import os

router = APIRouter(prefix="/incident", tags=["Acknowledge"])

@router.post("/{incident_id}/acknowledge")
def acknowledge_incident(incident_id: str):
    api_key = os.getenv("PAGERDUTY_API_KEY")
    headers = {
        "Authorization": f"Token token={api_key}",
        "Accept": "application/vnd.pagerduty+json;version=2",
        "Content-Type": "application/json"
    }

    url = f"https://api.pagerduty.com/incidents/{incident_id}"
    data = {
        "incident": {
            "type": "incident_reference",
            "status": "acknowledged"
        }
    }

    response = requests.put(url, headers=headers, json=data)
    return response.json()
