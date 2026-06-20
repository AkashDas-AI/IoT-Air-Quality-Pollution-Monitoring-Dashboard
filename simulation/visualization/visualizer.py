"""
Visualization & Monitoring Utilities.

This module provides lightweight visualization tools used during simulation
development, testing, debugging, and data inspection.

The visualizer is intentionally kept independent from Streamlit so that
developers can quickly inspect environmental telemetry directly from the
terminal while the simulation is running.

Responsibilities:

* Display real-time telemetry
* Print AQI summaries
* Show alert conditions
* Load and visualize historical datasets
* Generate quick charts for debugging
* Provide dataset statistics

This module serves as an intermediate visualization layer before data is
displayed inside the Streamlit dashboard.

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from simulation.config.settings import RAW_DATA_FILE


# ==========================================================
# VISUALIZER CLASS
# ==========================================================

class AirQualityVisualizer:
    """
    Visualization utility for simulation monitoring,
    debugging, and historical analysis.
    """

    def __init__(
        self,
        data_file: str | Path = RAW_DATA_FILE
    ) -> None:

        self.data_file = Path(data_file)

    # ======================================================
    # TERMINAL DISPLAY
    # ======================================================

    @staticmethod
    def display_reading(
        reading: dict
    ) -> None:
        """
        Display a formatted telemetry record.
        """

        print(
            f"[{reading['timestamp']}] "
            f"Temp: {reading['temperature']} °C | "
            f"Humidity: {reading['humidity']} % | "
            f"Gas: {reading['gas_ppm']} PPM | "
            f"AQI: {reading['aqi']} | "
            f"Status: {reading['status']} | "
            f"Alert: {reading['alert']}"
        )

    # ======================================================
    # LOAD DATA
    # ======================================================

    def load_dataset(
        self
    ) -> pd.DataFrame:
        """
        Load historical CSV data.
        """

        if not self.data_file.exists():

            return pd.DataFrame()

        return pd.read_csv(
            self.data_file
        )

    # ======================================================
    # DATASET SUMMARY
    # ======================================================

    def dataset_summary(
        self
    ) -> dict:
        """
        Generate dataset statistics.
        """

        dataframe = self.load_dataset()

        if dataframe.empty:

            return {
                "records": 0
            }

        return {
            "records": len(dataframe),
            "average_temperature":
                round(
                    dataframe["temperature"].mean(),
                    2
                ),
            "average_humidity":
                round(
                    dataframe["humidity"].mean(),
                    2
                ),
            "average_gas_ppm":
                round(
                    dataframe["gas_ppm"].mean(),
                    2
                ),
            "average_aqi":
                round(
                    dataframe["aqi"].mean(),
                    2
                ),
            "maximum_aqi":
                dataframe["aqi"].max(),
            "minimum_aqi":
                dataframe["aqi"].min()
        }

    # ======================================================
    # DISPLAY SUMMARY
    # ======================================================

    def print_summary(
        self
    ) -> None:
        """
        Print dataset statistics.
        """

        summary = self.dataset_summary()

        print("\nDataset Summary")
        print("-" * 50)

        for key, value in summary.items():

            print(
                f"{key:<25}: {value}"
            )

        print("-" * 50)

    # ======================================================
    # AQI TREND CHART
    # ======================================================

    def plot_aqi_trend(
        self
    ) -> None:
        """
        Plot AQI trend over time.
        """

        dataframe = self.load_dataset()

        if dataframe.empty:

            print(
                "No data available for plotting."
            )
            return

        plt.figure(
            figsize=(12, 6)
        )

        plt.plot(
            dataframe.index,
            dataframe["aqi"]
        )

        plt.title(
            "AQI Trend Analysis"
        )

        plt.xlabel(
            "Observation"
        )

        plt.ylabel(
            "AQI"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ======================================================
    # TEMPERATURE TREND CHART
    # ======================================================

    def plot_temperature_trend(
        self
    ) -> None:
        """
        Plot temperature trend.
        """

        dataframe = self.load_dataset()

        if dataframe.empty:

            print(
                "No data available for plotting."
            )
            return

        plt.figure(
            figsize=(12, 6)
        )

        plt.plot(
            dataframe.index,
            dataframe["temperature"]
        )

        plt.title(
            "Temperature Trend"
        )

        plt.xlabel(
            "Observation"
        )

        plt.ylabel(
            "Temperature (°C)"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ======================================================
    # HUMIDITY TREND CHART
    # ======================================================

    def plot_humidity_trend(
        self
    ) -> None:
        """
        Plot humidity trend.
        """

        dataframe = self.load_dataset()

        if dataframe.empty:

            print(
                "No data available for plotting."
            )
            return

        plt.figure(
            figsize=(12, 6)
        )

        plt.plot(
            dataframe.index,
            dataframe["humidity"]
        )

        plt.title(
            "Humidity Trend"
        )

        plt.xlabel(
            "Observation"
        )

        plt.ylabel(
            "Humidity (%)"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ======================================================
    # GAS TREND CHART
    # ======================================================

    def plot_gas_trend(
        self
    ) -> None:
        """
        Plot gas concentration trend.
        """

        dataframe = self.load_dataset()

        if dataframe.empty:

            print(
                "No data available for plotting."
            )
            return

        plt.figure(
            figsize=(12, 6)
        )

        plt.plot(
            dataframe.index,
            dataframe["gas_ppm"]
        )

        plt.title(
            "Gas Concentration Trend"
        )

        plt.xlabel(
            "Observation"
        )

        plt.ylabel(
            "Gas Concentration (PPM)"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.show()

    # ======================================================
    # POLLUTION CATEGORY COUNTS
    # ======================================================

    def plot_status_distribution(
        self
    ) -> None:
        """
        Plot pollution category distribution.
        """

        dataframe = self.load_dataset()

        if dataframe.empty:

            print(
                "No data available for plotting."
            )
            return

        dataframe["status"].value_counts().plot(
            kind="bar"
        )

        plt.title(
            "Pollution Status Distribution"
        )

        plt.xlabel(
            "Category"
        )

        plt.ylabel(
            "Count"
        )

        plt.tight_layout()

        plt.show()


# ==========================================================
# TEST EXECUTION
# ==========================================================

if __name__ == "__main__":

    visualizer = AirQualityVisualizer()

    visualizer.print_summary()

    # Uncomment as needed
    # visualizer.plot_aqi_trend()
    # visualizer.plot_temperature_trend()
    # visualizer.plot_humidity_trend()
    # visualizer.plot_gas_trend()
    # visualizer.plot_status_distribution()