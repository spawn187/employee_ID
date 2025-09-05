# file: __init__.py
import os, logging, requests
import azure.functions as func
from msgraph.core import GraphClient
from azure.identity import DefaultAzureCredential

TARGET_API_URL = os.getenv("TARGET_API_URL")  # pl. https://example.app/api/ids
TARGET_API_KEY = os.getenv("TARGET_API_KEY")  # ha kell kulcs a céloldalra

def get_graph_client():
    cred = DefaultAzureCredential()  # kezeli a Managed Identity-t Functiönben
    return GraphClient(credential=cred)

def fetch_all_users_with_employee_id(graph: GraphClient):
    # kérjük le a legfontosabb mezőket, és hagyjuk a Graphot lapozni
    url = "/users?$select=id,displayName,userPrincipalName,employeeId&$top=999"
    data = []
    while url:
        resp = graph.get(url)
        resp.raise_for_status()
        chunk = resp.json()
        data.extend(chunk.get("value", []))
        url = chunk.get("@odata.nextLink", None)
        if url:
            # A GraphClient-rel használhatod relatív formát:
            url = url.replace("https://graph.microsoft.com/v1.0", "")
    return data

def post_to_target(users):
    payload = [
        {
            "id": u.get("id"),
            "upn": u.get("userPrincipalName"),
            "displayName": u.get("displayName"),
            "employeeId": u.get("employeeId")
        }
        for u in users
        # ha üres employeeId-t nem akarsz küldeni:
        # if u.get("employeeId")
    ]
    headers = {"Content-Type": "application/json"}
    if TARGET_API_KEY:
        headers["Authorization"] = f"Bearer {TARGET_API_KEY}"
    r = requests.post(TARGET_API_URL, json=payload, headers=headers, timeout=30)
    r.raise_for_status()
    return r.status_code

# function.json-ban: "schedule": "0 0 * * * *"  -> percenként; példának
def main(mytimer: func.TimerRequest) -> None:
    logging.info("EmployeeId sync indul...")
    graph = get_graph_client()
    users = fetch_all_users_with_employee_id(graph)
    logging.info("Felhasználók száma: %d", len(users))
    if not TARGET_API_URL:
        logging.warning("TARGET_API_URL nincs beállítva, skip POST.")
        return
    status = post_to_target(users)
    logging.info("Célapp válaszkód: %s", status)