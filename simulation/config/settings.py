"""
Application Settings & Environment Configuration.

This module loads and exposes all runtime configuration values used by the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

Configuration values are loaded from environment variables defined inside
a local .env file. If a variable is not found, a safe default value is used.

Responsibilities:

* Load ThingSpeak configuration
* Load simulation timing parameters
* Load file paths
* Load pollution event settings
* Load dashboard configuration
* Load logging configuration
* Provide centralized access to runtime settings

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from pathlib import Path
from dotenv import load_dotenv
import os

# ==========================================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================================

load_dotenv()

# ==========================================================
# PROJECT ROOT
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

# ==========================================================
# THINGSPEAK CONFIGURATION
# ==========================================================

THINGSPEAK_API_KEY = os.getenv(
    "THINGSPEAK_API_KEY",
    ""
)

THINGSPEAK_CHANNEL_ID = os.getenv(
    "THINGSPEAK_CHANNEL_ID",
    ""
)

THINGSPEAK_BASE_URL = os.getenv(
    "THINGSPEAK_BASE_URL",
    "https://api.thingspeak.com/update"
)

# ==========================================================
# SIMULATION CONFIGURATION
# ==========================================================

SIMULATION_INTERVAL_SECONDS = int(
    os.getenv(
        "SIMULATION_INTERVAL_SECONDS",
        5
    )
)

CLOUD_UPLOAD_INTERVAL_SECONDS = int(
    os.getenv(
        "CLOUD_UPLOAD_INTERVAL_SECONDS",
        15
    )
)

LOG_INTERVAL_SECONDS = int(
    os.getenv(
        "LOG_INTERVAL_SECONDS",
        5
    )
)

# ==========================================================
# DATA FILE PATHS
# ==========================================================

RAW_DATA_PATH = os.getenv(
    "RAW_DATA_PATH",
    "data/raw/air_quality_report.csv"
)

PROCESSED_DATA_PATH = os.getenv(
    "PROCESSED_DATA_PATH",
    "data/processed/cleaned_air_quality.csv"
)

RAW_DATA_FILE = PROJECT_ROOT / RAW_DATA_PATH

PROCESSED_DATA_FILE = PROJECT_ROOT / PROCESSED_DATA_PATH

# ==========================================================
# AQI THRESHOLDS
# ==========================================================

AQI_GOOD_MAX = int(
    os.getenv(
        "AQI_GOOD_MAX",
        50
    )
)

AQI_MODERATE_MAX = int(
    os.getenv(
        "AQI_MODERATE_MAX",
        100
    )
)

AQI_POOR_MAX = int(
    os.getenv(
        "AQI_POOR_MAX",
        200
    )
)

AQI_HAZARDOUS_MAX = int(
    os.getenv(
        "AQI_HAZARDOUS_MAX",
        500
    )
)

# ==========================================================
# VIRTUAL SENSOR BASELINES
# ==========================================================

BASE_TEMPERATURE = float(
    os.getenv(
        "BASE_TEMPERATURE",
        28.0
    )
)

BASE_HUMIDITY = float(
    os.getenv(
        "BASE_HUMIDITY",
        60.0
    )
)

BASE_GAS_LEVEL = float(
    os.getenv(
        "BASE_GAS_LEVEL",
        120.0
    )
)

# ==========================================================
# POLLUTION SPIKE CONFIGURATION
# ==========================================================

POLLUTION_SPIKE_PROBABILITY = float(
    os.getenv(
        "POLLUTION_SPIKE_PROBABILITY",
        0.02
    )
)

POLLUTION_SPIKE_MIN = int(
    os.getenv(
        "POLLUTION_SPIKE_MIN",
        100
    )
)

POLLUTION_SPIKE_MAX = int(
    os.getenv(
        "POLLUTION_SPIKE_MAX",
        300
    )
)

# ==========================================================
# STREAMLIT CONFIGURATION
# ==========================================================

STREAMLIT_PORT = int(
    os.getenv(
        "STREAMLIT_PORT",
        8501
    )
)

# ==========================================================
# LOGGING CONFIGURATION
# ==========================================================

LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
).upper()

# ==========================================================
# MQTT CONFIGURATION (FUTURE EXPANSION)
# ==========================================================

MQTT_BROKER = os.getenv(
    "MQTT_BROKER",
    ""
)

MQTT_PORT = int(
    os.getenv(
        "MQTT_PORT",
        1883
    )
)

MQTT_TOPIC = os.getenv(
    "MQTT_TOPIC",
    "airquality/node1/data"
)

# ==========================================================
# EMAIL ALERT CONFIGURATION (FUTURE EXPANSION)
# ==========================================================

EMAIL_ENABLED = os.getenv(
    "EMAIL_ENABLED",
    "False"
).lower() == "true"

EMAIL_RECIPIENT = os.getenv(
    "EMAIL_RECIPIENT",
    ""
)

# ==========================================================
# TELEGRAM ALERT CONFIGURATION (FUTURE EXPANSION)
# ==========================================================

TELEGRAM_ENABLED = os.getenv(
    "TELEGRAM_ENABLED",
    "False"
).lower() == "true"

TELEGRAM_BOT_TOKEN = os.getenv(
    "TELEGRAM_BOT_TOKEN",
    ""
)

TELEGRAM_CHAT_ID = os.getenv(
    "TELEGRAM_CHAT_ID",
    ""
)

# ==========================================================
# OUTPUT DIRECTORIES
# ==========================================================

OUTPUTS_DIR = PROJECT_ROOT / "outputs"
CHARTS_DIR = OUTPUTS_DIR / "charts"
REPORTS_DIR = OUTPUTS_DIR / "reports"
LOGS_DIR = OUTPUTS_DIR / "logs"

# ==========================================================
# CREATE REQUIRED DIRECTORIES
# ==========================================================

for directory in [
    OUTPUTS_DIR,
    CHARTS_DIR,
    REPORTS_DIR,
    LOGS_DIR,
]:
    directory.mkdir(
        parents=True,
        exist_ok=True
    )

# ==========================================================
# DEBUG SUMMARY
# ==========================================================

SETTINGS_SUMMARY = {
    "project_root": str(PROJECT_ROOT),
    "raw_data_file": str(RAW_DATA_FILE),
    "processed_data_file": str(PROCESSED_DATA_FILE),
    "simulation_interval": SIMULATION_INTERVAL_SECONDS,
    "cloud_upload_interval": CLOUD_UPLOAD_INTERVAL_SECONDS,
    "log_level": LOG_LEVEL,
    "thingspeak_enabled": bool(THINGSPEAK_API_KEY),
}