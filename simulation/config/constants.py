"""
Project Constants.

This module contains all static constants used throughout the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The purpose of this file is to centralize thresholds, AQI ranges,
pollution classifications, simulation defaults, cloud field mappings,
and sensor calibration constants into a single location.

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

# ==========================================================
# PROJECT INFORMATION
# ==========================================================

PROJECT_NAME = "IoT-Based Air Quality & Pollution Monitoring Dashboard"
PROJECT_VERSION = "1.0.0"

# ==========================================================
# SIMULATION DEFAULTS
# ==========================================================

DEFAULT_TEMPERATURE = 28.0          # °C
DEFAULT_HUMIDITY = 60.0             # %
DEFAULT_GAS_PPM = 120.0             # Simulated gas concentration

TEMPERATURE_MIN = 15.0
TEMPERATURE_MAX = 45.0

HUMIDITY_MIN = 20.0
HUMIDITY_MAX = 95.0

GAS_PPM_MIN = 0.0
GAS_PPM_MAX = 1000.0

# ==========================================================
# SIMULATION RANDOM WALK SETTINGS
# ==========================================================

TEMPERATURE_VARIATION = 0.2
HUMIDITY_VARIATION = 1.0
GAS_VARIATION = 5.0

# ==========================================================
# POLLUTION EVENT CONFIGURATION
# ==========================================================

DEFAULT_POLLUTION_SPIKE_PROBABILITY = 0.02

POLLUTION_SPIKE_MIN = 100
POLLUTION_SPIKE_MAX = 300

# ==========================================================
# AQI BREAKPOINTS
# ==========================================================
#
# Simplified AQI categories used for project simulation.
# Can later be replaced with official CPCB or US-EPA
# concentration breakpoint calculations.
#

AQI_GOOD_MIN = 0
AQI_GOOD_MAX = 50

AQI_MODERATE_MIN = 51
AQI_MODERATE_MAX = 100

AQI_POOR_MIN = 101
AQI_POOR_MAX = 200

AQI_HAZARDOUS_MIN = 201
AQI_HAZARDOUS_MAX = 500

# ==========================================================
# POLLUTION STATUS LABELS
# ==========================================================

STATUS_GOOD = "Good"
STATUS_MODERATE = "Moderate"
STATUS_POOR = "Poor"
STATUS_HAZARDOUS = "Hazardous"

AQI_STATUS_MAP = {
    STATUS_GOOD: (AQI_GOOD_MIN, AQI_GOOD_MAX),
    STATUS_MODERATE: (AQI_MODERATE_MIN, AQI_MODERATE_MAX),
    STATUS_POOR: (AQI_POOR_MIN, AQI_POOR_MAX),
    STATUS_HAZARDOUS: (AQI_HAZARDOUS_MIN, AQI_HAZARDOUS_MAX),
}

# ==========================================================
# ALERT THRESHOLDS
# ==========================================================

ALERT_AQI_THRESHOLD = AQI_POOR_MIN

ALERT_STATUSES = {
    STATUS_POOR,
    STATUS_HAZARDOUS,
}

# ==========================================================
# MQ135 SENSOR CALIBRATION CONSTANTS
# ==========================================================
#
# Generic MQ135 approximation values.
# Can be adjusted later using real sensor calibration.
#

MQ135_CLEAN_AIR_RATIO = 3.6

MQ135_LOAD_RESISTANCE = 10.0  # kΩ

MQ135_CURVE_A = 116.6020682
MQ135_CURVE_B = -2.769034857

# ==========================================================
# ADC SETTINGS (ESP32)
# ==========================================================

ESP32_ADC_RESOLUTION = 4095

ESP32_REFERENCE_VOLTAGE = 3.3

# ==========================================================
# SENSOR POLLING INTERVALS
# ==========================================================

SENSOR_READ_INTERVAL_SECONDS = 5

CLOUD_UPLOAD_INTERVAL_SECONDS = 15

LOGGING_INTERVAL_SECONDS = 5

# ==========================================================
# CLOUD FIELD MAPPINGS
# ==========================================================

THINGSPEAK_FIELD_AQI = "field1"
THINGSPEAK_FIELD_TEMPERATURE = "field2"
THINGSPEAK_FIELD_HUMIDITY = "field3"
THINGSPEAK_FIELD_GAS = "field4"
THINGSPEAK_FIELD_STATUS = "field5"
THINGSPEAK_FIELD_ALERT = "field6"

# ==========================================================
# CSV COLUMN DEFINITIONS
# ==========================================================

CSV_COLUMNS = [
    "timestamp",
    "temperature",
    "humidity",
    "gas_ppm",
    "aqi",
    "status",
    "alert"
]

# ==========================================================
# LOGGING LEVELS
# ==========================================================

LOG_DEBUG = "DEBUG"
LOG_INFO = "INFO"
LOG_WARNING = "WARNING"
LOG_ERROR = "ERROR"

# ==========================================================
# LED STATUS DEFINITIONS (ESP32)
# ==========================================================

LED_GREEN = "GREEN"
LED_YELLOW = "YELLOW"
LED_RED = "RED"

STATUS_LED_MAPPING = {
    STATUS_GOOD: LED_GREEN,
    STATUS_MODERATE: LED_YELLOW,
    STATUS_POOR: LED_RED,
    STATUS_HAZARDOUS: LED_RED,
}

# ==========================================================
# BUZZER CONDITIONS
# ==========================================================

BUZZER_ENABLED_STATUSES = {
    STATUS_POOR,
    STATUS_HAZARDOUS,
}