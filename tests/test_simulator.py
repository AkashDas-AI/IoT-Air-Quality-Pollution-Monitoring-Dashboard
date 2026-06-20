"""
Environmental Simulation Engine Test Suite.

This module contains unit tests for the environmental simulation engine
used by the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The tests validate environmental telemetry generation, random environmental
updates, pollution event simulation, state management, reset behavior,
and simulator output structure.

Module Under Test:

* simulation.core.simulator

Class Under Test:

* AirQualitySimulator

Test Coverage:

Initialization
--------------

* Simulator creation
* Baseline value loading

Environmental Updates
---------------------

* Temperature updates
* Humidity updates
* Gas concentration updates

Reading Generation
------------------

* Telemetry structure
* Required keys
* Data types
* Valid ranges

Pollution Events
----------------

* Moderate pollution event
* Severe pollution event
* Hazardous pollution event

State Management
----------------

* Current state retrieval
* Simulator reset
* Baseline restoration

Author:
Akash Das

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from simulation.core.simulator import (
    AirQualitySimulator
)

from simulation.config.settings import (
    BASE_TEMPERATURE,
    BASE_HUMIDITY,
    BASE_GAS_LEVEL
)

from simulation.config.constants import (
    TEMPERATURE_MIN,
    TEMPERATURE_MAX,
    HUMIDITY_MIN,
    HUMIDITY_MAX,
    GAS_PPM_MIN,
    GAS_PPM_MAX
)


# ==========================================================
# INITIALIZATION TESTS
# ==========================================================

def test_simulator_creation():
    """
    Verify simulator creation.
    """

    simulator = AirQualitySimulator()

    assert isinstance(
        simulator,
        AirQualitySimulator
    )


def test_default_temperature():
    """
    Verify default temperature.
    """

    simulator = AirQualitySimulator()

    assert (
        simulator.temperature
        == BASE_TEMPERATURE
    )


def test_default_humidity():
    """
    Verify default humidity.
    """

    simulator = AirQualitySimulator()

    assert (
        simulator.humidity
        == BASE_HUMIDITY
    )


def test_default_gas_level():
    """
    Verify default gas level.
    """

    simulator = AirQualitySimulator()

    assert (
        simulator.gas_ppm
        == BASE_GAS_LEVEL
    )


# ==========================================================
# ENVIRONMENT UPDATE TESTS
# ==========================================================

def test_temperature_update():
    """
    Verify temperature update.
    """

    simulator = AirQualitySimulator()

    value = simulator._update_temperature()

    assert (
        TEMPERATURE_MIN
        <= value
        <= TEMPERATURE_MAX
    )


def test_humidity_update():
    """
    Verify humidity update.
    """

    simulator = AirQualitySimulator()

    value = simulator._update_humidity()

    assert (
        HUMIDITY_MIN
        <= value
        <= HUMIDITY_MAX
    )


def test_gas_update():
    """
    Verify gas update.
    """

    simulator = AirQualitySimulator()

    value = simulator._update_gas_ppm()

    assert (
        GAS_PPM_MIN
        <= value
        <= GAS_PPM_MAX
    )


def test_environment_update():
    """
    Verify environment update.
    """

    simulator = AirQualitySimulator()

    simulator.update_environment()

    assert (
        TEMPERATURE_MIN
        <= simulator.temperature
        <= TEMPERATURE_MAX
    )

    assert (
        HUMIDITY_MIN
        <= simulator.humidity
        <= HUMIDITY_MAX
    )

    assert (
        GAS_PPM_MIN
        <= simulator.gas_ppm
        <= GAS_PPM_MAX
    )


# ==========================================================
# READING GENERATION TESTS
# ==========================================================

def test_generate_reading_returns_dict():
    """
    Verify reading generation.
    """

    simulator = AirQualitySimulator()

    reading = simulator.generate_reading()

    assert isinstance(
        reading,
        dict
    )


def test_generate_reading_keys():
    """
    Verify reading structure.
    """

    simulator = AirQualitySimulator()

    reading = simulator.generate_reading()

    expected_keys = {
        "timestamp",
        "temperature",
        "humidity",
        "gas_ppm",
        "aqi",
        "status",
        "alert"
    }

    assert expected_keys.issubset(
        reading.keys()
    )


def test_generate_reading_ranges():
    """
    Verify generated values.
    """

    simulator = AirQualitySimulator()

    reading = simulator.generate_reading()

    assert (
        TEMPERATURE_MIN
        <= reading["temperature"]
        <= TEMPERATURE_MAX
    )

    assert (
        HUMIDITY_MIN
        <= reading["humidity"]
        <= HUMIDITY_MAX
    )

    assert (
        GAS_PPM_MIN
        <= reading["gas_ppm"]
        <= GAS_PPM_MAX
    )


# ==========================================================
# POLLUTION EVENT TESTS
# ==========================================================

def test_moderate_pollution_event():
    """
    Verify moderate event.
    """

    simulator = AirQualitySimulator()

    initial_value = simulator.gas_ppm

    simulator.trigger_pollution_event(
        "moderate"
    )

    assert (
        simulator.gas_ppm
        >= initial_value
    )


def test_severe_pollution_event():
    """
    Verify severe event.
    """

    simulator = AirQualitySimulator()

    initial_value = simulator.gas_ppm

    simulator.trigger_pollution_event(
        "severe"
    )

    assert (
        simulator.gas_ppm
        >= initial_value
    )


def test_hazardous_pollution_event():
    """
    Verify hazardous event.
    """

    simulator = AirQualitySimulator()

    initial_value = simulator.gas_ppm

    simulator.trigger_pollution_event(
        "hazardous"
    )

    assert (
        simulator.gas_ppm
        >= initial_value
    )


# ==========================================================
# CURRENT STATE TESTS
# ==========================================================

def test_current_state():
    """
    Verify state retrieval.
    """

    simulator = AirQualitySimulator()

    state = simulator.get_current_state()

    assert isinstance(
        state,
        dict
    )

    expected_keys = {
        "temperature",
        "humidity",
        "gas_ppm",
        "aqi",
        "status",
        "alert"
    }

    assert expected_keys.issubset(
        state.keys()
    )


# ==========================================================
# RESET TESTS
# ==========================================================

def test_reset():
    """
    Verify simulator reset.
    """

    simulator = AirQualitySimulator()

    simulator.trigger_pollution_event(
        "hazardous"
    )

    simulator.update_environment()

    simulator.reset()

    assert (
        simulator.temperature
        == BASE_TEMPERATURE
    )

    assert (
        simulator.humidity
        == BASE_HUMIDITY
    )

    assert (
        simulator.gas_ppm
        == BASE_GAS_LEVEL
    )


# ==========================================================
# MULTIPLE READING TEST
# ==========================================================

def test_multiple_readings():
    """
    Verify repeated readings.
    """

    simulator = AirQualitySimulator()

    for _ in range(25):

        reading = simulator.generate_reading()

        assert isinstance(
            reading,
            dict
        )

        assert (
            "aqi"
            in reading
        )


# ==========================================================
# STATE CONSISTENCY TEST
# ==========================================================

def test_state_consistency():
    """
    Verify simulator state.
    """

    simulator = AirQualitySimulator()

    simulator.generate_reading()

    state = simulator.get_current_state()

    assert (
        TEMPERATURE_MIN
        <= state["temperature"]
        <= TEMPERATURE_MAX
    )

    assert (
        HUMIDITY_MIN
        <= state["humidity"]
        <= HUMIDITY_MAX
    )

    assert (
        GAS_PPM_MIN
        <= state["gas_ppm"]
        <= GAS_PPM_MAX
    )