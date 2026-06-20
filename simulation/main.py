"""
Main Simulation Runtime.

This module serves as the primary execution entry point for the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The runtime orchestrates the complete simulation pipeline by:

1. Generating environmental telemetry
2. Computing AQI values
3. Evaluating pollution categories
4. Logging data locally
5. Uploading telemetry to ThingSpeak
6. Displaying real-time monitoring output

This workflow mirrors how a real ESP32-based deployment would operate,
allowing the entire system to be tested without physical hardware.

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

import time

from simulation.core.simulator import AirQualitySimulator
from simulation.core.logger import AirQualityLogger
from simulation.cloud.cloud_client import ThingSpeakClient
from simulation.visualization.visualizer import AirQualityVisualizer
from simulation.reporting.report_generator import AirQualityReportGenerator

from simulation.config.settings import (
    SIMULATION_INTERVAL_SECONDS,
    CLOUD_UPLOAD_INTERVAL_SECONDS
)

# ==========================================================
# MAIN APPLICATION
# ==========================================================

class AirQualityMonitoringSystem:
    """
    Main simulation controller.

    Coordinates:

    * Environment Simulation
    * AQI Processing
    * CSV Logging
    * Cloud Uploads
    * Real-Time Monitoring
    """

    def __init__(self) -> None:

        self.simulator = AirQualitySimulator()

        self.logger = AirQualityLogger()

        self.cloud_client = ThingSpeakClient()

        self.visualizer = AirQualityVisualizer()

        self.last_upload_time = 0.0

    # ======================================================
    # SINGLE EXECUTION CYCLE
    # ======================================================

    def run_cycle(
        self
    ) -> None:
        """
        Execute one simulation cycle.
        """

        reading = self.simulator.generate_reading()

        self.visualizer.display_reading(
            reading
        )

        self.logger.log_record(
            temperature=reading["temperature"],
            humidity=reading["humidity"],
            gas_ppm=reading["gas_ppm"],
            aqi=reading["aqi"],
            status=reading["status"],
            alert=reading["alert"]
        )

        self._upload_if_required(
            reading
        )

    # ======================================================
    # CLOUD UPLOAD CONTROL
    # ======================================================

    def _upload_if_required(
        self,
        reading: dict
    ) -> None:
        """
        Upload data according to upload interval.
        """

        current_time = time.time()

        if (
            current_time - self.last_upload_time
            < CLOUD_UPLOAD_INTERVAL_SECONDS
        ):
            return

        result = self.cloud_client.upload(
            temperature=reading["temperature"],
            humidity=reading["humidity"],
            gas_ppm=reading["gas_ppm"],
            aqi=reading["aqi"],
            status=reading["status"],
            alert=reading["alert"]
        )

        if result["success"]:

            print(
                "[Cloud] Upload successful."
            )

        else:

            print(
                f"[Cloud] Upload skipped/failed: "
                f"{result['message']}"
            )

        self.last_upload_time = current_time

    # ======================================================
    # CONTINUOUS EXECUTION
    # ======================================================

    def run(
        self
    ) -> None:
        """
        Start continuous simulation.
        """

        print("\n" + "=" * 70)
        print(
            "IoT-Based Air Quality & Pollution Monitoring Dashboard"
        )
        print("Simulation Runtime Started")
        print("=" * 70)

        print(
            f"\nSimulation Interval : "
            f"{SIMULATION_INTERVAL_SECONDS} sec"
        )

        print(
            f"Cloud Upload Interval : "
            f"{CLOUD_UPLOAD_INTERVAL_SECONDS} sec"
        )

        print("\nPress CTRL + C to stop.\n")

        try:

            while True:

                self.run_cycle()

                time.sleep(
                    SIMULATION_INTERVAL_SECONDS
                )

        except KeyboardInterrupt:

            print("\n")
            print("=" * 70)
            print("Simulation Stopped")
            print("=" * 70)

            print("\nFinal Dataset Summary:\n")

            self.visualizer.print_summary()

            print("\nGenerating Reports...\n")

            report_generator = (
                AirQualityReportGenerator()
            )

            report_generator.generate_all_reports()

            print("\nReport Generation Complete.")


# ==========================================================
# ENTRY POINT
# ==========================================================

def main() -> None:
    """
    Application entry point.
    """

    system = AirQualityMonitoringSystem()

    system.run()


if __name__ == "__main__":

    main()