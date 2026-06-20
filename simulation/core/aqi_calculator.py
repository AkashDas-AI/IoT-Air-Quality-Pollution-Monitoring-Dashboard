"""
Air Quality Index (AQI) Calculation Engine.

This module provides the analytical logic required to convert simulated or
real-world pollutant measurements into Air Quality Index (AQI) values and
human-readable pollution categories.

The implementation follows a simplified AQI model suitable for educational,
IoT, and portfolio projects while maintaining a structure that can later be
extended to official CPCB or US-EPA AQI standards.

Responsibilities:

* Convert pollutant concentration values into AQI values
* Classify AQI values into pollution categories
* Determine alert conditions
* Generate AQI result summaries
* Support both simulation and hardware deployments

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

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
# AQI CALCULATION
# ==========================================================

def calculate_aqi(
    gas_ppm: float
) -> int:
    """
    Convert gas concentration (PPM) into a simplified AQI value.

    Parameters
    ----------
    gas_ppm : float
        Pollutant concentration in parts per million.

    Returns
    -------
    int
        AQI value between 0 and 500.

    Notes
    -----
    This simplified model scales gas concentration values
    into the AQI range used by the project.

    Can later be replaced by official AQI formulas.
    """

    gas_ppm = max(0.0, gas_ppm)

    aqi = int((gas_ppm / 1000.0) * 500)

    return min(aqi, 500)


# ==========================================================
# AQI CATEGORY CLASSIFICATION
# ==========================================================

def classify_aqi(
    aqi: int
) -> str:
    """
    Convert AQI value into a pollution category.

    Parameters
    ----------
    aqi : int

    Returns
    -------
    str
        AQI category.
    """

    if aqi <= AQI_GOOD_MAX:
        return STATUS_GOOD

    if aqi <= AQI_MODERATE_MAX:
        return STATUS_MODERATE

    if aqi <= AQI_POOR_MAX:
        return STATUS_POOR

    return STATUS_HAZARDOUS


# ==========================================================
# ALERT EVALUATION
# ==========================================================

def is_alert_required(
    aqi: int
) -> bool:
    """
    Determine whether an alert should be triggered.

    Parameters
    ----------
    aqi : int

    Returns
    -------
    bool
    """

    return aqi >= ALERT_AQI_THRESHOLD


# ==========================================================
# COMPLETE AQI ANALYSIS
# ==========================================================

def evaluate_air_quality(
    gas_ppm: float
) -> dict:
    """
    Perform complete AQI analysis.

    Parameters
    ----------
    gas_ppm : float

    Returns
    -------
    dict

    Example
    -------
    {
        "gas_ppm": 350.0,
        "aqi": 175,
        "status": "Poor",
        "alert": True
    }
    """

    aqi = calculate_aqi(gas_ppm)

    status = classify_aqi(aqi)

    alert = is_alert_required(aqi)

    return {
        "gas_ppm": round(gas_ppm, 2),
        "aqi": aqi,
        "status": status,
        "alert": alert
    }


# ==========================================================
# AQI BREAKPOINT LOOKUP
# ==========================================================

def get_aqi_range(
    category: str
) -> tuple[int, int]:
    """
    Return AQI range for a category.

    Parameters
    ----------
    category : str

    Returns
    -------
    tuple[int, int]
    """

    ranges = {
        STATUS_GOOD: (0, AQI_GOOD_MAX),
        STATUS_MODERATE: (
            AQI_GOOD_MAX + 1,
            AQI_MODERATE_MAX
        ),
        STATUS_POOR: (
            AQI_MODERATE_MAX + 1,
            AQI_POOR_MAX
        ),
        STATUS_HAZARDOUS: (
            AQI_POOR_MAX + 1,
            AQI_HAZARDOUS_MAX
        )
    }

    return ranges.get(category, (0, 0))


# ==========================================================
# AQI SUMMARY STRING
# ==========================================================

def generate_aqi_summary(
    gas_ppm: float
) -> str:
    """
    Generate a human-readable AQI summary.

    Parameters
    ----------
    gas_ppm : float

    Returns
    -------
    str
    """

    result = evaluate_air_quality(gas_ppm)

    return (
        f"AQI: {result['aqi']} | "
        f"Status: {result['status']} | "
        f"Alert: {'YES' if result['alert'] else 'NO'}"
    )


# ==========================================================
# TEST EXECUTION
# ==========================================================

if __name__ == "__main__":

    sample_gas_ppm = 350.0

    result = evaluate_air_quality(sample_gas_ppm)

    print("\nAir Quality Analysis")
    print("-" * 40)
    print(f"Gas Concentration : {result['gas_ppm']} PPM")
    print(f"AQI               : {result['aqi']}")
    print(f"Status            : {result['status']}")
    print(f"Alert             : {result['alert']}")
    print("-" * 40)