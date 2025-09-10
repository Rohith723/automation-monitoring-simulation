import streamlit as st
import pandas as pd
from process_manager import get_demo_processes
from incident_logger import init_log, log_incident, get_incidents

st.set_page_config(page_title="Automation Monitoring Simulation", layout="wide")

st.title("⚙️ Automation Monitoring Simulation Dashboard")

# initialize log
init_log()

# session state for processes
if "processes" not in st.session_state:
    st.session_state["processes"] = get_demo_processes()

col1, col2 = st.columns([2,1])

with col1:
    st.subheader("Process Status")
    rows = []
    for process in st.session_state["processes"]:
        status = process.check_status()
        rows.append({
            "Process": process.name,
            "Status": status,
            "Restarts": process.restarts
        })
    df = pd.DataFrame(rows)
    st.table(df)

with col2:
    st.subheader("Actions")
    for process in st.session_state["processes"]:
        if st.button(f"Restart {process.name}"):
            old_status = process.status
            process.restart()
            log_incident(
                process.name,
                issue=f"Status was {old_status}",
                action="Manual Restart",
                escalated=False
            )
            st.success(f"{process.name} restarted successfully!")

st.subheader("📑 Incident Log")
if st.button("Simulate Auto Restart for Stopped Processes"):
    for process in st.session_state["processes"]:
        if process.status == "Stopped":
            process.restart()
            log_incident(
                process.name,
                issue="Stopped automatically detected",
                action="Auto Restart",
                escalated=False
            )
    st.rerun()  # ✅ updated API

incident_df = get_incidents()
st.dataframe(incident_df, use_container_width=True)

st.info("Incidents logged mimic real support workflows with escalation option.")

# Escalation
if not incident_df.empty:
    to_escalate = st.selectbox("Select incident to escalate", ["None"] + list(incident_df.index))
    if to_escalate != "None":
        idx = int(to_escalate)
        incident_df.loc[idx, "Escalated"] = True
        incident_df.to_csv("incidents.csv", index=False)
        st.success("Incident escalated.")
