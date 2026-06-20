"""
Utility Helper Functions.

This module contains reusable helper functions used throughout the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

Responsibilities:

* Random walk generation
* Environmental noise generation
* Pollution spike simulation
* Timestamp generation
* Value clamping
* Probability checks
* Data validation helpers

These functions are intentionally kept independent of business logic
so they can be reused by simulation, logging, analytics, dashboard,
and cloud communication modules.

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

import random
from datetime import datetime

import numpy as np


# ==========================================================
# TIMESTAMP UTILITIES
# ==========================================================

def get_timestamp() -> str:
    """
    Generate a formatted timestamp.

    Returns
    -------
    str
        Current timestamp in ISO-like format.

    Example
    -------
    2026-06-20 10:45:12
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ==========================================================
# NUMERIC UTILITIES
# ==========================================================

def clamp(
    value: float,
    minimum: float,
    maximum: float
) -> float:
    """
    Restrict a value to a specified range.

    Parameters
    ----------
    value : float
        Input value.
    minimum : float
        Lower bound.
    maximum : float
        Upper bound.

    Returns
    -------
    float
        Clamped value.
    """
    return max(minimum, min(value, maximum))


# ==========================================================
# RANDOM WALK GENERATION
# ==========================================================

def random_walk(
    current_value: float,
    step_size: float
) -> float:
    """
    Generate the next value using a random walk.

    Parameters
    ----------
    current_value : float
        Current simulated value.

    step_size : float
        Maximum allowed positive or negative change.

    Returns
    -------
    float
        Updated value.
    """
    change = random.uniform(
        -step_size,
        step_size
    )

    return current_value + change


# ==========================================================
# GAUSSIAN NOISE
# ==========================================================

def gaussian_noise(
    mean: float = 0.0,
    std_dev: float = 1.0
) -> float:
    """
    Generate Gaussian noise.

    Parameters
    ----------
    mean : float
        Mean of distribution.

    std_dev : float
        Standard deviation.

    Returns
    -------
    float
        Random Gaussian value.
    """
    return np.random.normal(
        loc=mean,
        scale=std_dev
    )


# ==========================================================
# POLLUTION SPIKE GENERATOR
# ==========================================================

def generate_pollution_spike(
    probability: float,
    spike_min: float,
    spike_max: float
) -> float:
    """
    Simulate sudden pollution events.

    Examples:
    ---------
    * Vehicle traffic surge
    * Smoke emission
    * Gas leakage
    * Industrial discharge

    Parameters
    ----------
    probability : float
        Chance of spike occurring.

    spike_min : float
        Minimum spike magnitude.

    spike_max : float
        Maximum spike magnitude.

    Returns
    -------
    float
        Pollution spike value.
        Returns 0 if no event occurs.
    """
    if random.random() < probability:
        return random.uniform(
            spike_min,
            spike_max
        )

    return 0.0


# ==========================================================
# PROBABILITY CHECK
# ==========================================================

def event_occurs(
    probability: float
) -> bool:
    """
    Determine whether a probabilistic event occurs.

    Parameters
    ----------
    probability : float
        Value between 0 and 1.

    Returns
    -------
    bool
        True if event occurs.
    """
    return random.random() < probability


# ==========================================================
# SENSOR VALUE VALIDATION
# ==========================================================

def validate_sensor_value(
    value: float,
    minimum: float,
    maximum: float
) -> float:
    """
    Validate and clamp a sensor value.

    Parameters
    ----------
    value : float
        Sensor reading.

    minimum : float
        Minimum allowed value.

    maximum : float
        Maximum allowed value.

    Returns
    -------
    float
        Validated value.
    """
    return clamp(
        value,
        minimum,
        maximum
    )


# ==========================================================
# ENVIRONMENTAL FLUCTUATION MODEL
# ==========================================================

def environmental_fluctuation(
    current_value: float,
    variation: float,
    minimum: float,
    maximum: float
) -> float:
    """
    Generate realistic environmental fluctuations.

    Uses:
    -----
    Random Walk
    +
    Small Gaussian Noise

    Parameters
    ----------
    current_value : float
        Current sensor value.

    variation : float
        Maximum random walk step.

    minimum : float
        Lower bound.

    maximum : float
        Upper bound.

    Returns
    -------
    float
        Updated value.
    """
    updated_value = random_walk(
        current_value=current_value,
        step_size=variation
    )

    updated_value += gaussian_noise(
        mean=0,
        std_dev=variation * 0.15
    )

    return clamp(
        updated_value,
        minimum,
        maximum
    )


# ==========================================================
# AQI ALERT CHECK
# ==========================================================

def is_alert_required(
    aqi: int,
    threshold: int
) -> bool:
    """
    Determine whether an alert should be triggered.

    Parameters
    ----------
    aqi : int
        Calculated AQI.

    threshold : int
        Alert threshold.

    Returns
    -------
    bool
        True if alert required.
    """
    return aqi >= threshold


# ==========================================================
# DATA ROUNDING
# ==========================================================

def round_sensor_value(
    value: float,
    digits: int = 2
) -> float:
    """
    Round a sensor value.

    Parameters
    ----------
    value : float
        Input value.

    digits : int
        Decimal precision.

    Returns
    -------
    float
        Rounded value.
    """
    return round(value, digits)