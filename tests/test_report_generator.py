"""
Report Generator Test Suite.

This module contains unit tests for the report generation engine used by the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The tests validate dataset loading, statistics generation, pollution
distribution analysis, environmental assessment logic, report content
creation, TXT report generation, PDF report generation, and complete
report workflow execution.

Module Under Test:

* simulation.reporting.report_generator

Class Under Test:

* AirQualityReportGenerator

Test Coverage:

Dataset Handling
----------------

* Dataset loading
* Dataset validation
* Empty dataset handling

Statistics
----------

* Record counting
* Average calculations
* AQI statistics
* Alert statistics

Pollution Analysis
------------------

* Pollution distribution
* Category counting

Assessment Engine
-----------------

* Environmental assessment generation
* AQI interpretation

Report Content
--------------

* Text report generation
* Report formatting
* Required report sections

Report Export
-------------

* TXT report creation
* PDF report creation
* Output file validation

Author:
Akash Das

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from pathlib import Path

import pandas as pd

from simulation.reporting.report_generator import (
    AirQualityReportGenerator
)


# ==========================================================
# TEST DATASET
# ==========================================================

TEST_DATA_FILE = Path(
    "tests/test_air_quality_dataset.csv"
)

TEST_OUTPUT_TXT = Path(
    "outputs/reports/air_quality_report.txt"
)

TEST_OUTPUT_PDF = Path(
    "outputs/reports/air_quality_report.pdf"
)


# ==========================================================
# TEST DATA CREATION
# ==========================================================

def create_test_dataset():
    """
    Create temporary dataset.
    """

    dataframe = pd.DataFrame(
        [
            {
                "timestamp": "2026-01-01 10:00:00",
                "temperature": 28.0,
                "humidity": 60.0,
                "gas_ppm": 100.0,
                "aqi": 50,
                "status": "Good",
                "alert": False
            },
            {
                "timestamp": "2026-01-01 10:05:00",
                "temperature": 30.0,
                "humidity": 65.0,
                "gas_ppm": 300.0,
                "aqi": 150,
                "status": "Poor",
                "alert": True
            }
        ]
    )

    dataframe.to_csv(
        TEST_DATA_FILE,
        index=False
    )


# ==========================================================
# DATASET TESTS
# ==========================================================

def test_dataset_loading():
    """
    Verify dataset loading.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    dataframe = generator.load_dataset()

    assert isinstance(
        dataframe,
        pd.DataFrame
    )

    assert len(dataframe) == 2


def test_dataset_statistics():
    """
    Verify statistics generation.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    stats = (
        generator.dataset_statistics()
    )

    assert isinstance(
        stats,
        dict
    )

    assert stats["records"] == 2
    assert stats["maximum_aqi"] == 150
    assert stats["minimum_aqi"] == 50
    assert stats["alert_events"] == 1


# ==========================================================
# POLLUTION DISTRIBUTION TESTS
# ==========================================================

def test_pollution_distribution():
    """
    Verify category distribution.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    distribution = (
        generator.pollution_distribution()
    )

    assert isinstance(
        distribution,
        dict
    )

    assert distribution["Good"] == 1
    assert distribution["Poor"] == 1


# ==========================================================
# ASSESSMENT TESTS
# ==========================================================

def test_environmental_assessment():
    """
    Verify assessment generation.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    assessment = (
        generator.environmental_assessment()
    )

    assert isinstance(
        assessment,
        str
    )

    assert len(
        assessment
    ) > 0


# ==========================================================
# REPORT TEXT TESTS
# ==========================================================

def test_build_report_text():
    """
    Verify report content.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    report = (
        generator.build_report_text()
    )

    assert isinstance(
        report,
        str
    )

    assert (
        "AIR QUALITY MONITORING REPORT"
        in report
    )

    assert (
        "DATASET SUMMARY"
        in report
    )

    assert (
        "POLLUTION DISTRIBUTION"
        in report
    )

    assert (
        "ENVIRONMENTAL ASSESSMENT"
        in report
    )


# ==========================================================
# TXT REPORT TESTS
# ==========================================================

def test_generate_txt_report():
    """
    Verify TXT export.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    report_path = (
        generator.generate_txt_report()
    )

    assert report_path.exists()

    content = report_path.read_text(
        encoding="utf-8"
    )

    assert (
        "AIR QUALITY MONITORING REPORT"
        in content
    )


# ==========================================================
# PDF REPORT TESTS
# ==========================================================

def test_generate_pdf_report():
    """
    Verify PDF export.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    report_path = (
        generator.generate_pdf_report()
    )

    assert report_path.exists()

    assert (
        report_path.suffix
        == ".pdf"
    )


# ==========================================================
# COMPLETE REPORT TEST
# ==========================================================

def test_generate_all_reports():
    """
    Verify full report workflow.
    """

    create_test_dataset()

    generator = (
        AirQualityReportGenerator(
            TEST_DATA_FILE
        )
    )

    generator.generate_all_reports()

    assert TEST_OUTPUT_TXT.exists()
    assert TEST_OUTPUT_PDF.exists()


# ==========================================================
# CLEANUP TEST
# ==========================================================

def test_cleanup():
    """
    Remove temporary test files.
    """

    if TEST_DATA_FILE.exists():
        TEST_DATA_FILE.unlink()

    assert not TEST_DATA_FILE.exists()