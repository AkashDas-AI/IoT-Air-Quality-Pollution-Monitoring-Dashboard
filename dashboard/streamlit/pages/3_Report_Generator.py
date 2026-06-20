"""
Report Generator Dashboard.

This page provides reporting and export capabilities for the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The Report Generator allows users to:

* Generate environmental summaries
* Analyze AQI statistics
* Review pollution events
* Export datasets
* Download generated reports
* Produce portfolio-ready environmental assessments

The module operates using historical telemetry stored within:

    data/raw/air_quality_report.csv

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from datetime import datetime
from pathlib import Path

import pandas as pd
import streamlit as st

from simulation.config.settings import RAW_DATA_FILE


# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Report Generator",
    page_icon="📄",
    layout="wide"
)

# ==========================================================
# DATA LOADER
# ==========================================================

@st.cache_data
def load_dataset() -> pd.DataFrame:
    """
    Load historical dataset.
    """

    data_file = Path(RAW_DATA_FILE)

    if not data_file.exists():
        return pd.DataFrame()

    try:

        return pd.read_csv(data_file)

    except Exception:

        return pd.DataFrame()


# ==========================================================
# REPORT GENERATION
# ==========================================================

def generate_report(
    dataframe: pd.DataFrame
) -> str:
    """
    Generate textual report.
    """

    total_records = len(dataframe)

    avg_temperature = round(
        dataframe["temperature"].mean(),
        2
    )

    avg_humidity = round(
        dataframe["humidity"].mean(),
        2
    )

    avg_gas = round(
        dataframe["gas_ppm"].mean(),
        2
    )

    avg_aqi = round(
        dataframe["aqi"].mean(),
        2
    )

    max_aqi = int(
        dataframe["aqi"].max()
    )

    min_aqi = int(
        dataframe["aqi"].min()
    )

    total_alerts = int(
        dataframe["alert"].sum()
    )

    report = f"""
============================================================
AIR QUALITY MONITORING REPORT
============================================================

Generated On:
{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

------------------------------------------------------------
DATASET SUMMARY
------------------------------------------------------------

Total Records      : {total_records}
Average AQI        : {avg_aqi}
Maximum AQI        : {max_aqi}
Minimum AQI        : {min_aqi}

Average Temperature: {avg_temperature} °C
Average Humidity   : {avg_humidity} %
Average Gas PPM    : {avg_gas}

------------------------------------------------------------
ALERT SUMMARY
------------------------------------------------------------

Total Alert Events : {total_alerts}

------------------------------------------------------------
PROJECT
------------------------------------------------------------

IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das

============================================================
END OF REPORT
============================================================
"""

    return report


# ==========================================================
# PAGE HEADER
# ==========================================================

st.title("📄 Air Quality Report Generator")

st.markdown(
    """
    Generate environmental reports, review historical
    performance, and export telemetry datasets.
    """
)

st.divider()

# ==========================================================
# LOAD DATA
# ==========================================================

df = load_dataset()

if df.empty:

    st.warning(
        "No telemetry data available.\n\n"
        "Run the simulator first."
    )

    st.stop()

# ==========================================================
# REPORT SETTINGS
# ==========================================================

st.subheader("Report Configuration")

record_count = st.slider(
    "Records Included",
    min_value=10,
    max_value=len(df),
    value=min(100, len(df))
)

report_df = df.tail(record_count)

# ==========================================================
# REPORT METRICS
# ==========================================================

st.divider()

st.subheader("Report Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Records",
        len(report_df)
    )

with col2:

    st.metric(
        "Average AQI",
        round(
            report_df["aqi"].mean(),
            2
        )
    )

with col3:

    st.metric(
        "Maximum AQI",
        int(
            report_df["aqi"].max()
        )
    )

with col4:

    st.metric(
        "Total Alerts",
        int(
            report_df["alert"].sum()
        )
    )

# ==========================================================
# REPORT CONTENT
# ==========================================================

st.divider()

st.subheader("Generated Report")

report_text = generate_report(
    report_df
)

st.text_area(
    label="Report Preview",
    value=report_text,
    height=500
)

# ==========================================================
# DOWNLOAD REPORT
# ==========================================================

st.divider()

st.subheader("Export Options")

st.download_button(
    label="⬇ Download TXT Report",
    data=report_text,
    file_name="air_quality_report.txt",
    mime="text/plain"
)

csv_data = report_df.to_csv(
    index=False
)

st.download_button(
    label="⬇ Download CSV Dataset",
    data=csv_data,
    file_name="air_quality_dataset.csv",
    mime="text/csv"
)

# ==========================================================
# DATASET PREVIEW
# ==========================================================

st.divider()

st.subheader("Dataset Preview")

st.dataframe(
    report_df,
    use_container_width=True
)

# ==========================================================
# FOOTER
# ==========================================================

st.divider()

st.caption(
    "Report Generator Module | "
    "IoT-Based Air Quality & Pollution Monitoring Dashboard"
)