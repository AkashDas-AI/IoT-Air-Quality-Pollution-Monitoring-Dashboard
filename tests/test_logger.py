"""
Logger Module Test Suite.

This module contains unit tests for the CSV-based telemetry logging engine
used by the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The tests validate dataset creation, record insertion, historical retrieval,
dataset clearing, metadata generation, and CSV persistence behavior.

Module Under Test:

* simulation.core.logger

Class Under Test:

* AirQualityLogger

Test Coverage:

File Initialization
-------------------

* Automatic CSV creation
* Header generation
* Empty dataset initialization

Record Logging
--------------

* Record insertion
* Data persistence
* Multiple record handling

Dataset Retrieval
-----------------

* Full dataset loading
* Latest record retrieval
* Recent record retrieval

Dataset Management
------------------

* Record counting
* Dataset clearing
* Empty dataset handling

Metadata
--------

* File information generation
* Path validation
* Dataset statistics

Author:
Akash Das

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from pathlib import Path

import pandas as pd

from simulation.core.logger import AirQualityLogger
from simulation.config.constants import CSV_COLUMNS


# ==========================================================
# TEST FIXTURE
# ==========================================================

TEST_FILE = Path(
    "tests/test_air_quality_log.csv"
)


# ==========================================================
# FILE INITIALIZATION TESTS
# ==========================================================

def test_logger_creates_file():
    """
    Verify logger creates CSV file.
    """

    if TEST_FILE.exists():
        TEST_FILE.unlink()

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    assert TEST_FILE.exists()


def test_logger_creates_headers():
    """
    Verify CSV headers exist.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    dataframe = pd.read_csv(
        TEST_FILE
    )

    assert list(
        dataframe.columns
    ) == CSV_COLUMNS


# ==========================================================
# RECORD LOGGING TESTS
# ==========================================================

def test_log_record():
    """
    Verify single record insertion.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.clear_dataset()

    logger.log_record(
        temperature=28.5,
        humidity=60.0,
        gas_ppm=150.0,
        aqi=75,
        status="Moderate",
        alert=False
    )

    dataframe = logger.load_data()

    assert len(dataframe) == 1


def test_log_multiple_records():
    """
    Verify multiple records.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.clear_dataset()

    for index in range(5):

        logger.log_record(
            temperature=25 + index,
            humidity=60,
            gas_ppm=100,
            aqi=50,
            status="Good",
            alert=False
        )

    assert (
        logger.total_records()
        == 5
    )


# ==========================================================
# DATASET LOADING TESTS
# ==========================================================

def test_load_data_returns_dataframe():
    """
    Verify dataframe loading.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    dataframe = logger.load_data()

    assert isinstance(
        dataframe,
        pd.DataFrame
    )


def test_latest_record():
    """
    Verify latest record retrieval.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.clear_dataset()

    logger.log_record(
        temperature=30,
        humidity=65,
        gas_ppm=200,
        aqi=100,
        status="Moderate",
        alert=False
    )

    latest = logger.get_latest_record()

    assert latest is not None

    assert (
        latest["temperature"]
        == 30
    )


def test_recent_records():
    """
    Verify recent record retrieval.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.clear_dataset()

    for index in range(10):

        logger.log_record(
            temperature=index,
            humidity=60,
            gas_ppm=100,
            aqi=50,
            status="Good",
            alert=False
        )

    recent = logger.get_recent_records(
        count=5
    )

    assert len(recent) == 5


# ==========================================================
# DATASET SIZE TESTS
# ==========================================================

def test_total_records():
    """
    Verify record counting.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.clear_dataset()

    for _ in range(3):

        logger.log_record(
            temperature=25,
            humidity=60,
            gas_ppm=100,
            aqi=50,
            status="Good",
            alert=False
        )

    assert (
        logger.total_records()
        == 3
    )


# ==========================================================
# DATASET CLEARING TESTS
# ==========================================================

def test_clear_dataset():
    """
    Verify dataset reset.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.log_record(
        temperature=25,
        humidity=60,
        gas_ppm=100,
        aqi=50,
        status="Good",
        alert=False
    )

    logger.clear_dataset()

    dataframe = logger.load_data()

    assert dataframe.empty


def test_empty_dataset_latest_record():
    """
    Verify empty dataset behavior.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    logger.clear_dataset()

    assert (
        logger.get_latest_record()
        is None
    )


# ==========================================================
# FILE INFO TESTS
# ==========================================================

def test_file_info():
    """
    Verify metadata generation.
    """

    logger = AirQualityLogger(
        file_path=TEST_FILE
    )

    info = logger.get_file_info()

    assert isinstance(
        info,
        dict
    )

    assert "file_path" in info
    assert "exists" in info
    assert "records" in info


# ==========================================================
# CLEANUP TEST
# ==========================================================

def test_cleanup():
    """
    Remove temporary test file.
    """

    if TEST_FILE.exists():
        TEST_FILE.unlink()

    assert not TEST_FILE.exists()