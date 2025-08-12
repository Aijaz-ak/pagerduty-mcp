from fastapi import APIRouter
import requests
import os

router = APIRouter(prefix="/incident", tags=["Incident Details"])

@router.get("/{incident_id}")
def get_incident_details(incident_id: str):
    api_key = os.getenv("PAGERDUTY_API_KEY")
    headers = {
        "Authorization": f"Token token={api_key}",
        "Accept": "application/vnd.pagerduty+json;version=2"
    }

    url = f"https://api.pagerduty.com/incidents/{incident_id}"
    response = requests.get(url, headers=headers)
    return response.json()
