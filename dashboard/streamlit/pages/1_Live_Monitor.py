"""
Live Monitoring Dashboard.

This page provides real-time monitoring of environmental telemetry generated
by the simulation engine or collected from an ESP32-based deployment.

The Live Monitor acts as the operational dashboard used to observe:

* Current AQI
* Temperature
* Humidity
* Gas Concentration
* Pollution Status
* Alert Conditions

The page automatically refreshes and displays the latest available
environmental readings from the project's CSV datastore.

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from simulation.config.settings import RAW_DATA_FILE


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Live Monitor",
    page_icon="📡",
    layout="wide"
)

# ==========================================================
# DATA LOADER
# ==========================================================

@st.cache_data(ttl=5)
def load_dataset() -> pd.DataFrame:
    """
    Load latest telemetry dataset.
    """

    data_file = Path(RAW_DATA_FILE)

    if not data_file.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(data_file)

    except Exception:
        return pd.DataFrame()


# ==========================================================
# PAGE HEADER
# ==========================================================

st.title("📡 Live Air Quality Monitor")

st.markdown(
    """
    Real-time environmental monitoring dashboard displaying
    current air quality conditions and pollution alerts.
    """
)

st.divider()

# ==========================================================
# LOAD DATA
# ==========================================================

df = load_dataset()

if df.empty:

    st.warning(
        "No telemetry data found.\n\n"
        "Run the simulator first:\n\n"
        "`python -m simulation.main`"
    )

    st.stop()

# ==========================================================
# LATEST RECORD
# ==========================================================

latest = df.iloc[-1]

# ==========================================================
# CURRENT STATUS
# ==========================================================

st.subheader("Current Environmental Conditions")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:

    st.metric(
        "AQI",
        int(latest["aqi"])
    )

with col2:

    st.metric(
        "Temperature",
        f"{latest['temperature']:.2f} °C"
    )

with col3:

    st.metric(
        "Humidity",
        f"{latest['humidity']:.2f} %"
    )

with col4:

    st.metric(
        "Gas PPM",
        f"{latest['gas_ppm']:.2f}"
    )

with col5:

    alert_status = (
        "🚨 ALERT"
        if latest["alert"]
        else "✅ SAFE"
    )

    st.metric(
        "System Status",
        alert_status
    )

# ==========================================================
# AIR QUALITY STATUS
# ==========================================================

st.divider()

status = latest["status"]

if status == "Good":

    st.success(
        f"Air Quality Status: {status}"
    )

elif status == "Moderate":

    st.warning(
        f"Air Quality Status: {status}"
    )

elif status == "Poor":

    st.error(
        f"Air Quality Status: {status}"
    )

else:

    st.error(
        f"Air Quality Status: {status}"
    )

# ==========================================================
# LIVE AQI TREND
# ==========================================================

st.divider()

st.subheader("AQI Trend (Recent Readings)")

recent_df = df.tail(50).copy()

aqi_chart = px.line(
    recent_df,
    x=recent_df.index,
    y="aqi",
    title="Recent AQI Trend",
    markers=True
)

aqi_chart.update_layout(
    xaxis_title="Reading Number",
    yaxis_title="AQI"
)

st.plotly_chart(
    aqi_chart,
    use_container_width=True
)

# ==========================================================
# TEMPERATURE & HUMIDITY
# ==========================================================

st.divider()

col1, col2 = st.columns(2)

with col1:

    temp_chart = px.line(
        recent_df,
        x=recent_df.index,
        y="temperature",
        title="Temperature Trend"
    )

    temp_chart.update_layout(
        xaxis_title="Reading Number",
        yaxis_title="Temperature (°C)"
    )

    st.plotly_chart(
        temp_chart,
        use_container_width=True
    )

with col2:

    humidity_chart = px.line(
        recent_df,
        x=recent_df.index,
        y="humidity",
        title="Humidity Trend"
    )

    humidity_chart.update_layout(
        xaxis_title="Reading Number",
        yaxis_title="Humidity (%)"
    )

    st.plotly_chart(
        humidity_chart,
        use_container_width=True
    )

# ==========================================================
# GAS CONCENTRATION TREND
# ==========================================================

st.divider()

st.subheader("Gas Concentration Trend")

gas_chart = px.line(
    recent_df,
    x=recent_df.index,
    y="gas_ppm",
    title="Gas Concentration (PPM)",
    markers=True
)

gas_chart.update_layout(
    xaxis_title="Reading Number",
    yaxis_title="Gas Concentration (PPM)"
)

st.plotly_chart(
    gas_chart,
    use_container_width=True
)

# ==========================================================
# ALERT SUMMARY
# ==========================================================

st.divider()

st.subheader("Alert Summary")

total_alerts = int(
    df["alert"].sum()
)

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Total Alerts",
        total_alerts
    )

with col2:

    st.metric(
        "Total Records",
        len(df)
    )

# ==========================================================
# LATEST RECORD DETAILS
# ==========================================================

st.divider()

st.subheader("Latest Reading Details")

st.dataframe(
    pd.DataFrame([latest]),
    use_container_width=True
)

# ==========================================================
# RECENT TELEMETRY
# ==========================================================

st.divider()

st.subheader("Recent Telemetry Records")

st.dataframe(
    df.tail(20),
    use_container_width=True
)