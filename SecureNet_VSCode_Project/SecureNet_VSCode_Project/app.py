from pathlib import Path
import pandas as pd
import streamlit as st
from securenet.config import settings
from securenet.database import init_db, fetch, summary, clear_data
from securenet.collector import collect_file

st.set_page_config(page_title="SecureNet SOC Dashboard", page_icon="🛡️", layout="wide")
st.title("🛡️ SecureNet")
st.caption("Beginner-friendly security operations and risk monitoring prototype")

try:
    init_db()
except Exception as e:
    st.error(f"Database error: {e}")
    st.stop()

with st.sidebar:
    st.header("Log collection")
    source = st.radio("Choose log source", ["Sample log", "Configured log file"])
    st.caption(f"Database: {settings.db_type.upper()}")
    st.caption(f"Detection rule: {settings.threshold} failures / {settings.window_minutes} minutes")
    if st.button("Collect and analyse", type="primary", use_container_width=True):
        path = Path(__file__).parent / "data" / "sample_auth.log" if source == "Sample log" else settings.auth_log_path
        try:
            result = collect_file(path)
            st.success(f"Parsed {result['parsed']} events; generated {len(result['alerts'])} alerts.")
        except Exception as e:
            st.error(f"Collection failed: {e}")
    if st.button("Refresh dashboard", use_container_width=True):
        st.rerun()
    if st.button("Clear database", use_container_width=True):
        clear_data()
        st.rerun()

events_count, alerts_count, ips_count = summary()
a,b,c = st.columns(3)
a.metric("Events stored", events_count)
b.metric("Alerts generated", alerts_count)
c.metric("Unique source IPs", ips_count)

st.subheader("Security alerts")
alerts = fetch("alerts", 200)
if alerts:
    df = pd.DataFrame(alerts)
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("No alerts yet. Select Sample log and click Collect and analyse.")

st.subheader("Authentication events")
events = fetch("events", 500)
if events:
    df = pd.DataFrame(events)
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.subheader("Events by source IP")
    st.bar_chart(df.groupby("source_ip").size().sort_values(ascending=False))
else:
    st.info("No events stored yet.")

st.divider()
st.caption("Educational prototype only. No packet inspection, automatic blocking, login system or production SIEM capability. Keep the dashboard local.")
