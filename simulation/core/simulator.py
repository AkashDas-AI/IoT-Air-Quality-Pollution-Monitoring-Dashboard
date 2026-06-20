"""
Environmental Simulation Engine.

This module generates realistic environmental telemetry for the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The simulator is designed to emulate how an actual ESP32 + MQ135 +
DHT22 deployment would behave in production by continuously generating:

* Temperature
* Humidity
* Gas Concentration (PPM)
* AQI
* Pollution Status
* Alert Conditions

The simulation combines:

1. Random Walk Modeling
2. Gaussian Environmental Noise
3. Sudden Pollution Events

to create realistic and continuously evolving air quality conditions.

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

import random

from simulation.config.settings import (
    BASE_TEMPERATURE,
    BASE_HUMIDITY,
    BASE_GAS_LEVEL,
    POLLUTION_SPIKE_PROBABILITY,
    POLLUTION_SPIKE_MIN,
    POLLUTION_SPIKE_MAX
)

from simulation.config.constants import (
    TEMPERATURE_MIN,
    TEMPERATURE_MAX,
    HUMIDITY_MIN,
    HUMIDITY_MAX,
    GAS_PPM_MIN,
    GAS_PPM_MAX,
    TEMPERATURE_VARIATION,
    HUMIDITY_VARIATION,
    GAS_VARIATION
)

from simulation.utils.helpers import (
    environmental_fluctuation,
    generate_pollution_spike,
    get_timestamp,
    round_sensor_value
)

from simulation.core.aqi_calculator import (
    evaluate_air_quality
)


# ==========================================================
# AIR QUALITY SIMULATOR
# ==========================================================

class AirQualitySimulator:
    """
    Environmental telemetry simulator.

    Simulates:

    * Temperature
    * Humidity
    * Gas Concentration
    * AQI
    * Pollution Category
    * Alert Status

    Example
    -------
    simulator = AirQualitySimulator()

    reading = simulator.generate_reading()

    print(reading)
    """

    def __init__(self) -> None:

        self.temperature = BASE_TEMPERATURE
        self.humidity = BASE_HUMIDITY
        self.gas_ppm = BASE_GAS_LEVEL

    # ======================================================
    # TEMPERATURE MODEL
    # ======================================================

    def _update_temperature(
        self
    ) -> float:

        self.temperature = environmental_fluctuation(
            current_value=self.temperature,
            variation=TEMPERATURE_VARIATION,
            minimum=TEMPERATURE_MIN,
            maximum=TEMPERATURE_MAX
        )

        return self.temperature

    # ======================================================
    # HUMIDITY MODEL
    # ======================================================

    def _update_humidity(
        self
    ) -> float:

        self.humidity = environmental_fluctuation(
            current_value=self.humidity,
            variation=HUMIDITY_VARIATION,
            minimum=HUMIDITY_MIN,
            maximum=HUMIDITY_MAX
        )

        return self.humidity

    # ======================================================
    # GAS MODEL
    # ======================================================

    def _update_gas_ppm(
        self
    ) -> float:

        self.gas_ppm = environmental_fluctuation(
            current_value=self.gas_ppm,
            variation=GAS_VARIATION,
            minimum=GAS_PPM_MIN,
            maximum=GAS_PPM_MAX
        )

        pollution_spike = generate_pollution_spike(
            probability=POLLUTION_SPIKE_PROBABILITY,
            spike_min=POLLUTION_SPIKE_MIN,
            spike_max=POLLUTION_SPIKE_MAX
        )

        self.gas_ppm += pollution_spike

        self.gas_ppm = min(
            self.gas_ppm,
            GAS_PPM_MAX
        )

        return self.gas_ppm

    # ======================================================
    # ENVIRONMENT UPDATE
    # ======================================================

    def update_environment(
        self
    ) -> None:
        """
        Update all environmental variables.
        """

        self._update_temperature()
        self._update_humidity()
        self._update_gas_ppm()

    # ======================================================
    # SENSOR READING GENERATION
    # ======================================================

    def generate_reading(
        self
    ) -> dict:
        """
        Generate a complete telemetry record.

        Returns
        -------
        dict
        """

        self.update_environment()

        air_quality = evaluate_air_quality(
            self.gas_ppm
        )

        return {
            "timestamp": get_timestamp(),

            "temperature": round_sensor_value(
                self.temperature
            ),

            "humidity": round_sensor_value(
                self.humidity
            ),

            "gas_ppm": round_sensor_value(
                self.gas_ppm
            ),

            "aqi": air_quality["aqi"],

            "status": air_quality["status"],

            "alert": air_quality["alert"]
        }

    # ======================================================
    # POLLUTION EVENT
    # ======================================================

    def trigger_pollution_event(
        self,
        severity: str = "moderate"
    ) -> None:
        """
        Force a pollution event.

        Parameters
        ----------
        severity : str

        Options:
        --------
        moderate
        severe
        hazardous
        """

        severity = severity.lower()

        if severity == "moderate":

            self.gas_ppm += random.uniform(
                80,
                150
            )

        elif severity == "severe":

            self.gas_ppm += random.uniform(
                200,
                350
            )

        elif severity == "hazardous":

            self.gas_ppm += random.uniform(
                400,
                600
            )

        self.gas_ppm = min(
            self.gas_ppm,
            GAS_PPM_MAX
        )

    # ======================================================
    # RESET SIMULATION
    # ======================================================

    def reset(
        self
    ) -> None:
        """
        Reset simulator to baseline values.
        """

        self.temperature = BASE_TEMPERATURE
        self.humidity = BASE_HUMIDITY
        self.gas_ppm = BASE_GAS_LEVEL

    # ======================================================
    # CURRENT STATE
    # ======================================================

    def get_current_state(
        self
    ) -> dict:
        """
        Return current simulator state.
        """

        air_quality = evaluate_air_quality(
            self.gas_ppm
        )

        return {
            "temperature": round_sensor_value(
                self.temperature
            ),

            "humidity": round_sensor_value(
                self.humidity
            ),

            "gas_ppm": round_sensor_value(
                self.gas_ppm
            ),

            "aqi": air_quality["aqi"],

            "status": air_quality["status"],

            "alert": air_quality["alert"]
        }


# ==========================================================
# TEST EXECUTION
# ==========================================================

if __name__ == "__main__":

    simulator = AirQualitySimulator()

    print("\nAir Quality Simulation Test")
    print("-" * 70)

    for _ in range(10):

        reading = simulator.generate_reading()

        print(
            f"{reading['timestamp']} | "
            f"Temp: {reading['temperature']} °C | "
            f"Humidity: {reading['humidity']} % | "
            f"Gas: {reading['gas_ppm']} PPM | "
            f"AQI: {reading['aqi']} | "
            f"Status: {reading['status']} | "
            f"Alert: {reading['alert']}"
        )