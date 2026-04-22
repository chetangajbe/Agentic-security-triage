from langchain.tools import tool

@tool
def get_user_ad_details(username: str):
    """Queries Active Directory to get user's department, manager, and account status."""
    # Placeholder for AD/Entra ID lookup logic
    return {
        "username": username,
        "department": "Finance",
        "manager": "Jane Doe",
        "status": "Active"
    }