import requests
from langchain.tools import tool

@tool
def fetch_sentinel_incidents(workspace_id: str, tenant_id: str):
    """Fetches the latest active security incidents from Microsoft Sentinel."""
    # Logic for Sentinel REST API call goes here
    # Documentation: https://learn.microsoft.com/en-us/rest/api/securityinsights/
    return "Incident ID: 12345 - Suspicious Brute Force on User: Admin01"

@tool
def update_incident_status(incident_id: str, comment: str):
    """Updates a Sentinel incident with a draft response or status change."""
    return f"Successfully added comment to {incident_id}: {comment}"