"""
Data Logging & CSV Persistence Engine.

This module is responsible for storing generated air quality telemetry into
persistent CSV files for historical analysis, dashboard visualization, and
report generation.

The logger acts as the bridge between the simulation engine and long-term
data storage by ensuring that every generated environmental observation is
recorded with a timestamp and standardized schema.

Responsibilities:

* Create CSV files automatically
* Initialize headers when files do not exist
* Append new telemetry records
* Load historical datasets
* Retrieve recent observations
* Export data for analytics and dashboards
* Maintain a consistent project-wide data schema

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

from pathlib import Path
from datetime import datetime

import pandas as pd

from simulation.config.settings import RAW_DATA_FILE
from simulation.config.constants import CSV_COLUMNS


# ==========================================================
# LOGGER CLASS
# ==========================================================

class AirQualityLogger:
    """
    CSV-based telemetry logger.

    Stores environmental monitoring records inside:

        data/raw/air_quality_report.csv

    Example Row:

    timestamp,temperature,humidity,gas_ppm,aqi,status,alert
    2026-06-20 10:15:00,28.5,61.2,140.3,70,Moderate,False
    """

    def __init__(
        self,
        file_path: str | Path = RAW_DATA_FILE
    ) -> None:

        self.file_path = Path(file_path)

        self.file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self._initialize_file()

    # ======================================================
    # FILE INITIALIZATION
    # ======================================================

    def _initialize_file(self) -> None:
        """
        Create CSV file with headers if it does not exist
        or exists but is empty.
        """

        if (
            not self.file_path.exists()
            or self.file_path.stat().st_size == 0
        ):

            dataframe = pd.DataFrame(
                columns=CSV_COLUMNS
            )

            dataframe.to_csv(
                self.file_path,
                index=False
            )

    # ======================================================
    # LOG RECORD
    # ======================================================

    def log_record(
        self,
        temperature: float,
        humidity: float,
        gas_ppm: float,
        aqi: int,
        status: str,
        alert: bool
    ) -> None:
        """
        Append a telemetry record to the CSV file.
        """

        record = {
            "timestamp": datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            "temperature": round(
                temperature,
                2
            ),
            "humidity": round(
                humidity,
                2
            ),
            "gas_ppm": round(
                gas_ppm,
                2
            ),
            "aqi": int(aqi),
            "status": status,
            "alert": bool(alert)
        }

        dataframe = pd.DataFrame([record])

        dataframe.to_csv(
            self.file_path,
            mode="a",
            header=False,
            index=False
        )

    # ======================================================
    # LOAD DATASET
    # ======================================================

    def load_data(
        self
    ) -> pd.DataFrame:
        """
        Load complete dataset.

        Returns
        -------
        pd.DataFrame
        """

        if not self.file_path.exists():
            return pd.DataFrame(
                columns=CSV_COLUMNS
            )

        return pd.read_csv(
            self.file_path
        )

    # ======================================================
    # GET LATEST RECORD
    # ======================================================

    def get_latest_record(
        self
    ) -> dict | None:
        """
        Retrieve the most recent observation.

        Returns
        -------
        dict | None
        """

        dataframe = self.load_data()

        if dataframe.empty:
            return None

        return dataframe.iloc[-1].to_dict()

    # ======================================================
    # GET LAST N RECORDS
    # ======================================================

    def get_recent_records(
        self,
        count: int = 10
    ) -> pd.DataFrame:
        """
        Retrieve the most recent N records.
        """

        dataframe = self.load_data()

        if dataframe.empty:
            return dataframe

        return dataframe.tail(count)

    # ======================================================
    # DATASET SIZE
    # ======================================================

    def total_records(
        self
    ) -> int:
        """
        Return total number of stored records.
        """

        dataframe = self.load_data()

        return len(dataframe)

    # ======================================================
    # CLEAR DATASET
    # ======================================================

    def clear_dataset(
        self
    ) -> None:
        """
        Reset dataset while preserving headers.
        """

        dataframe = pd.DataFrame(
            columns=CSV_COLUMNS
        )

        dataframe.to_csv(
            self.file_path,
            index=False
        )

    # ======================================================
    # FILE INFORMATION
    # ======================================================

    def get_file_info(
        self
    ) -> dict:
        """
        Return metadata about the log file.
        """

        return {
            "file_path": str(self.file_path),
            "exists": self.file_path.exists(),
            "records": self.total_records()
        }


# ==========================================================
# TEST EXECUTION
# ==========================================================

if __name__ == "__main__":

    logger = AirQualityLogger()

    logger.log_record(
        temperature=29.4,
        humidity=64.7,
        gas_ppm=185.2,
        aqi=92,
        status="Moderate",
        alert=False
    )

    print("\nLogger Test")
    print("-" * 40)
    print("Latest Record:")
    print(logger.get_latest_record())
    print("-" * 40)
    print(
        f"Total Records: "
        f"{logger.total_records()}"
    )