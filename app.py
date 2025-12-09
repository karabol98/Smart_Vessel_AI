import streamlit as st
import pandas as pd
import numpy as np
import time
import random

# --- ΡΥΘΜΙΣΕΙΣ ΣΕΛΙΔΑΣ ---
st.set_page_config(
    page_title="Thinx AI Commander",
    page_icon="🚢",
    layout="wide"
)

# --- CSS ΓΙΑ "PRO" FEEL ---
st.markdown("""
<style>
    .stMetric {
        background-color: #0e1117;
        border: 1px solid #303030;
        padding: 10px;
        border-radius: 5px;
    }
    .stAlert {
        padding: 1rem;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# --- MOCK AI ENGINE ---
def get_ai_analysis(temp, rpm, pressure):
    """Generates a structured engineering report"""
    time.sleep(1) # Simulation delay
    
    causes = [
        "Hydraulic seizure in Cylinder 4",
        "Coolant pump voltage fluctuation",
        "Turbocharger wastegate failure",
        "Satellite link latency sync error"
    ]
    
    rec_actions = [
        "Initiate Emergency Protocol A-12.",
        "Switch to backup satellite link & reduce RPM.",
        "Cycle main power unit (Reboot).",
        "Deploy on-site maintenance team at next port."
    ]
    
    return {
        "status": "CRITICAL FAILURE",
        "cause": random.choice(causes),
        "action": random.choice(rec_actions),
        "confidence": f"{random.randint(89, 99)}%"
    }

# --- DATA GENERATOR ---
def get_telemetry():
    # Temperature (Normal: 45-55)
    temp = np.random.normal(50, 2)
    # RPM (Normal: 800-900)
    rpm = np.random.normal(850, 10)
    # Pressure (Normal: 6.0-6.5 Bar)
    pressure = np.random.normal(6.2, 0.1)
    
    # Random Anomaly Trigger (5% chance)
    if np.random.rand() > 0.95:
        temp += 40  # Overheating
        rpm -= 300  # Engine dying
        pressure -= 2.0 # Pressure drop
        anomaly = True
    else:
        anomaly = False
        
    # Fake GPS Movement (moving slightly)
    lat = 37.9838 + (np.random.rand() * 0.01) # Near Athens
    lon = 23.7275 + (np.random.rand() * 0.01)
    
    return temp, rpm, pressure, lat, lon, anomaly

# --- SIDEBAR (Ship Info) ---
with st.sidebar:
    st.header("📡 Connection Status")
    st.success("Connected: SatLink-5X (Thinx)")
    st.markdown("---")
    st.header("🚢 Vessel Details")
    st.info("**Name:** AEGEAN RUNNER")
    st.write("**ID:** IMO 948372")
    st.write("**Dest:** Rotterdam, NL")
    st.write("**Cargo:** LNG Gas")
    
    st.markdown("---")
    start_btn = st.button("▶ START MONITORING", type="primary")
    stop_btn = st.button("⏹ STOP")

# --- MAIN DASHBOARD ---
st.title("🛰️ Smart Vessel AI: Command Center")
st.markdown("Real-time telemetry monitoring with **GenAI Diagnostics**.")

# 1. TOP METRICS ROW
m1, m2, m3, m4 = st.columns(4)
metric_temp = m1.empty()
metric_rpm = m2.empty()
metric_press = m3.empty()
metric_status = m4.empty()

# 2. CHARTS & MAP AREA
col_charts, col_ai = st.columns([2, 1])

with col_charts:
    st.subheader("Telemetry Streams")
    chart_temp = st.line_chart([])
    chart_rpm = st.line_chart([])

with col_ai:
    st.subheader("📍 Live Location")
    map_holder = st.empty()
    st.subheader("🧠 AI Copilot Log")
    log_holder = st.empty()

# --- INITIAL STATE ---
if "df" not in st.session_state:
    st.session_state.df = pd.DataFrame(columns=["Temp", "RPM", "Pressure"])

# --- LOOP ---
if start_btn:
    log_holder.info("System Initialized. Scanning sensors...")
    
    for _ in range(200):
        # Get Data
        t, r, p, lat, lon, is_critical = get_telemetry()
        
        # Update Dataframe
        new_data = pd.DataFrame([[t, r, p]], columns=["Temp", "RPM", "Pressure"])
        st.session_state.df = pd.concat([st.session_state.df, new_data], ignore_index=True).tail(50)
        
        # Update Metrics (Color logic)
        metric_temp.metric("Engine Temp", f"{t:.1f}°C", delta=f"{t-50:.1f} °C", delta_color="inverse")
        metric_rpm.metric("Engine RPM", f"{int(r)}", delta=f"{int(r-850)}")
        metric_press.metric("Oil Pressure", f"{p:.1f} Bar")
        
        # Update Charts
        chart_temp.line_chart(st.session_state.df["Temp"])
        chart_rpm.line_chart(st.session_state.df["RPM"])
        
        # Update Map
        map_df = pd.DataFrame({'lat': [lat], 'lon': [lon]})
        map_holder.map(map_df, zoom=10)

        # AI LOGIC
        if is_critical:
            metric_status.error("CRITICAL")
            log_holder.warning("⚠️ Anomaly Detected. Analyzing...")
            
            # Get Mock Analysis
            report = get_ai_analysis(t, r, p)
            
            # Display Nice Report
            log_holder.markdown(f"""
            ### 🚨 AI DIAGNOSTIC REPORT
            **Status:** `{report['status']}`  
            **Confidence:** `{report['confidence']}`
            
            **Root Cause Analysis:** {report['cause']}
            
            **Recommended Action:** > {report['action']}
            """)
            
            time.sleep(4) # Pause to read
        else:
            metric_status.success("OPTIMAL")
            log_holder.success("✅ Systems Nominal. AI Standby.")
            time.sleep(0.2)
            
    st.stop()