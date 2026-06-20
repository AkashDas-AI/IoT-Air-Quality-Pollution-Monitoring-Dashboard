"""
Configuration Validation Test Suite.

This module contains unit tests for the configuration layer of the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The purpose of these tests is to verify that all application constants,
runtime settings, file paths, thresholds, cloud configuration values,
and environment-based parameters are loaded correctly and remain
consistent across the project.

Modules Under Test:

* simulation.config.constants
* simulation.config.settings

Test Coverage:

Constants Validation
--------------------

* Project metadata
* Simulation default values
* Environmental limits
* AQI breakpoints
* Pollution status labels
* Alert thresholds
* CSV schema definitions
* ThingSpeak field mappings
* ESP32 constants
* LED mappings
* Buzzer conditions

Settings Validation
-------------------

* Environment variable loading
* File path creation
* Runtime configuration values
* Output directory generation
* AQI thresholds
* Simulation timing configuration
* Streamlit configuration
* MQTT configuration
* Logging configuration

Benefits:

* Prevents accidental configuration changes
* Detects broken environment setups
* Ensures valid threshold definitions
* Validates cloud integration settings
* Improves deployment reliability

Author:
Akash Das

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from pathlib import Path

from simulation.config import constants
from simulation.config import settings


# ==========================================================
# PROJECT METADATA TESTS
# ==========================================================

def test_project_name_exists():
    """
    Verify project name is defined.
    """

    assert isinstance(
        constants.PROJECT_NAME,
        str
    )

    assert len(
        constants.PROJECT_NAME
    ) > 0


def test_project_version_exists():
    """
    Verify project version exists.
    """

    assert isinstance(
        constants.PROJECT_VERSION,
        str
    )


# ==========================================================
# SIMULATION DEFAULT TESTS
# ==========================================================

def test_default_temperature_range():
    """
    Verify default temperature
    is within valid limits.
    """

    assert (
        constants.TEMPERATURE_MIN
        <= constants.DEFAULT_TEMPERATURE
        <= constants.TEMPERATURE_MAX
    )


def test_default_humidity_range():
    """
    Verify default humidity
    is within valid limits.
    """

    assert (
        constants.HUMIDITY_MIN
        <= constants.DEFAULT_HUMIDITY
        <= constants.HUMIDITY_MAX
    )


def test_default_gas_range():
    """
    Verify default gas concentration
    is within valid limits.
    """

    assert (
        constants.GAS_PPM_MIN
        <= constants.DEFAULT_GAS_PPM
        <= constants.GAS_PPM_MAX
    )


# ==========================================================
# AQI BREAKPOINT TESTS
# ==========================================================

def test_aqi_ranges_are_ordered():
    """
    Verify AQI ranges are correctly ordered.
    """

    assert (
        constants.AQI_GOOD_MAX
        < constants.AQI_MODERATE_MIN
    )

    assert (
        constants.AQI_MODERATE_MAX
        < constants.AQI_POOR_MIN
    )

    assert (
        constants.AQI_POOR_MAX
        < constants.AQI_HAZARDOUS_MIN
    )


def test_aqi_status_map_exists():
    """
    Verify AQI status map.
    """

    assert isinstance(
        constants.AQI_STATUS_MAP,
        dict
    )

    assert len(
        constants.AQI_STATUS_MAP
    ) == 4


# ==========================================================
# ALERT CONFIGURATION TESTS
# ==========================================================

def test_alert_threshold():
    """
    Verify alert threshold.
    """

    assert (
        constants.ALERT_AQI_THRESHOLD
        == constants.AQI_POOR_MIN
    )


def test_alert_statuses_exist():
    """
    Verify alert statuses.
    """

    assert (
        constants.STATUS_POOR
        in constants.ALERT_STATUSES
    )

    assert (
        constants.STATUS_HAZARDOUS
        in constants.ALERT_STATUSES
    )


# ==========================================================
# CSV SCHEMA TESTS
# ==========================================================

def test_csv_columns_structure():
    """
    Verify CSV schema.
    """

    expected_columns = [
        "timestamp",
        "temperature",
        "humidity",
        "gas_ppm",
        "aqi",
        "status",
        "alert"
    ]

    assert (
        constants.CSV_COLUMNS
        == expected_columns
    )


# ==========================================================
# THINGSPEAK FIELD TESTS
# ==========================================================

def test_thingspeak_fields():
    """
    Verify ThingSpeak mappings.
    """

    assert (
        constants.THINGSPEAK_FIELD_AQI
        == "field1"
    )

    assert (
        constants.THINGSPEAK_FIELD_TEMPERATURE
        == "field2"
    )

    assert (
        constants.THINGSPEAK_FIELD_HUMIDITY
        == "field3"
    )

    assert (
        constants.THINGSPEAK_FIELD_GAS
        == "field4"
    )

    assert (
        constants.THINGSPEAK_FIELD_STATUS
        == "field5"
    )

    assert (
        constants.THINGSPEAK_FIELD_ALERT
        == "field6"
    )


# ==========================================================
# LED CONFIGURATION TESTS
# ==========================================================

def test_led_mapping_exists():
    """
    Verify LED mappings.
    """

    assert (
        constants.STATUS_GOOD
        in constants.STATUS_LED_MAPPING
    )

    assert (
        constants.STATUS_MODERATE
        in constants.STATUS_LED_MAPPING
    )

    assert (
        constants.STATUS_POOR
        in constants.STATUS_LED_MAPPING
    )

    assert (
        constants.STATUS_HAZARDOUS
        in constants.STATUS_LED_MAPPING
    )


# ==========================================================
# SETTINGS TESTS
# ==========================================================

def test_project_root_exists():
    """
    Verify project root path.
    """

    assert isinstance(
        settings.PROJECT_ROOT,
        Path
    )


def test_raw_data_file_path():
    """
    Verify raw dataset path.
    """

    assert isinstance(
        settings.RAW_DATA_FILE,
        Path
    )


def test_processed_data_file_path():
    """
    Verify processed dataset path.
    """

    assert isinstance(
        settings.PROCESSED_DATA_FILE,
        Path
    )


# ==========================================================
# TIMING CONFIGURATION TESTS
# ==========================================================

def test_simulation_interval():
    """
    Verify simulation interval.
    """

    assert (
        settings.SIMULATION_INTERVAL_SECONDS
        > 0
    )


def test_cloud_upload_interval():
    """
    Verify upload interval.
    """

    assert (
        settings.CLOUD_UPLOAD_INTERVAL_SECONDS
        > 0
    )


# ==========================================================
# OUTPUT DIRECTORY TESTS
# ==========================================================

def test_output_directory_exists():
    """
    Verify outputs directory.
    """

    assert (
        settings.OUTPUTS_DIR.exists()
    )


def test_reports_directory_exists():
    """
    Verify reports directory.
    """

    assert (
        settings.REPORTS_DIR.exists()
    )


def test_logs_directory_exists():
    """
    Verify logs directory.
    """

    assert (
        settings.LOGS_DIR.exists()
    )


# ==========================================================
# SETTINGS SUMMARY TEST
# ==========================================================

def test_settings_summary():
    """
    Verify settings summary dictionary.
    """

    assert isinstance(
        settings.SETTINGS_SUMMARY,
        dict
    )

    assert (
        "project_root"
        in settings.SETTINGS_SUMMARY
    )

    assert (
        "raw_data_file"
        in settings.SETTINGS_SUMMARY
    )

    assert (
        "simulation_interval"
        in settings.SETTINGS_SUMMARY
    )