"""
AQI Calculation Engine Test Suite.

This module contains unit tests for the AQI calculation engine used by the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The tests validate the complete air quality evaluation workflow including
AQI computation, pollution category classification, alert generation,
AQI range lookup, and summary creation.

Module Under Test:

* simulation.core.aqi_calculator

Functions Tested:

* calculate_aqi()
* classify_aqi()
* is_alert_required()
* evaluate_air_quality()
* get_aqi_range()
* generate_aqi_summary()

Test Coverage:

AQI Calculation
---------------

* Zero concentration handling
* Normal concentration handling
* High concentration handling
* AQI upper limit enforcement

AQI Classification
------------------

* Good category
* Moderate category
* Poor category
* Hazardous category
* Boundary conditions

Alert Logic
-----------

* Alert disabled below threshold
* Alert enabled at threshold
* Alert enabled above threshold

Air Quality Evaluation
----------------------

* Complete result structure
* Returned values
* Status correctness
* Alert correctness

AQI Range Lookup
----------------

* Good range
* Moderate range
* Poor range
* Hazardous range
* Invalid category handling

Summary Generation
------------------

* Summary formatting
* AQI display
* Status display
* Alert display

Author:
Akash Das

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from simulation.core.aqi_calculator import (
    calculate_aqi,
    classify_aqi,
    is_alert_required,
    evaluate_air_quality,
    get_aqi_range,
    generate_aqi_summary
)

from simulation.config.constants import (
    AQI_GOOD_MAX,
    AQI_MODERATE_MAX,
    AQI_POOR_MAX,
    AQI_HAZARDOUS_MAX,
    STATUS_GOOD,
    STATUS_MODERATE,
    STATUS_POOR,
    STATUS_HAZARDOUS,
    ALERT_AQI_THRESHOLD
)


# ==========================================================
# AQI CALCULATION TESTS
# ==========================================================

def test_calculate_aqi_zero():
    """
    Verify AQI for zero concentration.
    """

    assert calculate_aqi(0.0) == 0


def test_calculate_aqi_normal():
    """
    Verify AQI calculation for
    normal gas concentration.
    """

    assert calculate_aqi(100.0) == 50


def test_calculate_aqi_midrange():
    """
    Verify AQI calculation for
    mid-range concentration.
    """

    assert calculate_aqi(500.0) == 250


def test_calculate_aqi_upper_limit():
    """
    Verify AQI does not exceed 500.
    """

    assert calculate_aqi(2000.0) == 500


def test_calculate_aqi_negative_value():
    """
    Negative concentration should
    be treated as zero.
    """

    assert calculate_aqi(-100.0) == 0


# ==========================================================
# AQI CLASSIFICATION TESTS
# ==========================================================

def test_classify_good():
    """
    Verify Good classification.
    """

    assert classify_aqi(25) == STATUS_GOOD


def test_classify_moderate():
    """
    Verify Moderate classification.
    """

    assert classify_aqi(75) == STATUS_MODERATE


def test_classify_poor():
    """
    Verify Poor classification.
    """

    assert classify_aqi(150) == STATUS_POOR


def test_classify_hazardous():
    """
    Verify Hazardous classification.
    """

    assert classify_aqi(300) == STATUS_HAZARDOUS


# ==========================================================
# CLASSIFICATION BOUNDARY TESTS
# ==========================================================

def test_good_boundary():
    """
    Verify Good upper boundary.
    """

    assert classify_aqi(
        AQI_GOOD_MAX
    ) == STATUS_GOOD


def test_moderate_boundary():
    """
    Verify Moderate upper boundary.
    """

    assert classify_aqi(
        AQI_MODERATE_MAX
    ) == STATUS_MODERATE


def test_poor_boundary():
    """
    Verify Poor upper boundary.
    """

    assert classify_aqi(
        AQI_POOR_MAX
    ) == STATUS_POOR


def test_hazardous_boundary():
    """
    Verify Hazardous classification.
    """

    assert classify_aqi(
        AQI_HAZARDOUS_MAX
    ) == STATUS_HAZARDOUS


# ==========================================================
# ALERT TESTS
# ==========================================================

def test_alert_below_threshold():
    """
    Verify alert is disabled
    below threshold.
    """

    assert not is_alert_required(
        ALERT_AQI_THRESHOLD - 1
    )


def test_alert_at_threshold():
    """
    Verify alert is enabled
    at threshold.
    """

    assert is_alert_required(
        ALERT_AQI_THRESHOLD
    )


def test_alert_above_threshold():
    """
    Verify alert remains enabled
    above threshold.
    """

    assert is_alert_required(
        ALERT_AQI_THRESHOLD + 50
    )


# ==========================================================
# COMPLETE EVALUATION TESTS
# ==========================================================

def test_evaluate_air_quality_returns_dict():
    """
    Verify evaluation result type.
    """

    result = evaluate_air_quality(350.0)

    assert isinstance(
        result,
        dict
    )


def test_evaluate_air_quality_keys():
    """
    Verify expected keys exist.
    """

    result = evaluate_air_quality(350.0)

    expected_keys = {
        "gas_ppm",
        "aqi",
        "status",
        "alert"
    }

    assert expected_keys.issubset(
        result.keys()
    )


def test_evaluate_air_quality_values():
    """
    Verify evaluation output.
    """

    result = evaluate_air_quality(350.0)

    assert result["gas_ppm"] == 350.0
    assert result["aqi"] == 175
    assert result["status"] == STATUS_POOR
    assert result["alert"] is True


# ==========================================================
# AQI RANGE LOOKUP TESTS
# ==========================================================

def test_good_range_lookup():
    """
    Verify Good AQI range.
    """

    assert get_aqi_range(
        STATUS_GOOD
    ) == (0, AQI_GOOD_MAX)


def test_moderate_range_lookup():
    """
    Verify Moderate AQI range.
    """

    assert get_aqi_range(
        STATUS_MODERATE
    ) == (
        AQI_GOOD_MAX + 1,
        AQI_MODERATE_MAX
    )


def test_poor_range_lookup():
    """
    Verify Poor AQI range.
    """

    assert get_aqi_range(
        STATUS_POOR
    ) == (
        AQI_MODERATE_MAX + 1,
        AQI_POOR_MAX
    )


def test_hazardous_range_lookup():
    """
    Verify Hazardous AQI range.
    """

    assert get_aqi_range(
        STATUS_HAZARDOUS
    ) == (
        AQI_POOR_MAX + 1,
        AQI_HAZARDOUS_MAX
    )


def test_invalid_range_lookup():
    """
    Verify invalid category handling.
    """

    assert get_aqi_range(
        "INVALID"
    ) == (0, 0)


# ==========================================================
# SUMMARY TESTS
# ==========================================================

def test_summary_generation():
    """
    Verify summary creation.
    """

    summary = generate_aqi_summary(
        350.0
    )

    assert isinstance(
        summary,
        str
    )

    assert "AQI:" in summary
    assert "Status:" in summary
    assert "Alert:" in summary


def test_summary_contains_expected_values():
    """
    Verify summary content.
    """

    summary = generate_aqi_summary(
        350.0
    )

    assert "175" in summary
    assert STATUS_POOR in summary
    assert "YES" in summary