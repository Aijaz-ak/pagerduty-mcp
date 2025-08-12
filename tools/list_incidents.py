from fastapi import APIRouter
import requests
import os

router = APIRouter(prefix="/incidents", tags=["Incidents"])

@router.get("/")
def list_incidents():
    api_key = os.getenv("PAGERDUTY_API_KEY")
    headers = {
        "Authorization": f"Token token={api_key}",
        "Accept": "application/vnd.pagerduty+json;version=2"
    }

    response = requests.get("https://api.pagerduty.com/incidents", headers=headers)
    return response.json()
