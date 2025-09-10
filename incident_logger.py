import pandas as pd
import os
from datetime import datetime

INCIDENT_FILE = "incidents.csv"

def init_log():
    """Create CSV with headers if missing or empty."""
    if not os.path.exists(INCIDENT_FILE) or os.path.getsize(INCIDENT_FILE) == 0:
        df = pd.DataFrame(columns=["Timestamp","Process","Issue","Action","Escalated"])
        df.to_csv(INCIDENT_FILE, index=False)

def log_incident(process, issue, action, escalated=False):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df = pd.DataFrame([{
        "Timestamp": timestamp,
        "Process": process,
        "Issue": issue,
        "Action": action,
        "Escalated": escalated
    }])
    df.to_csv(INCIDENT_FILE, mode="a", header=not os.path.exists(INCIDENT_FILE) or os.path.getsize(INCIDENT_FILE)==0, index=False)

def get_incidents():
    if os.path.exists(INCIDENT_FILE) and os.path.getsize(INCIDENT_FILE) > 0:
        return pd.read_csv(INCIDENT_FILE)
    else:
        return pd.DataFrame(columns=["Timestamp","Process","Issue","Action","Escalated"])
