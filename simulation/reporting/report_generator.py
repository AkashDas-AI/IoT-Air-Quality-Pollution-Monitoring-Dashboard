"""
Air Quality Report Generator.

This module generates professional TXT and PDF reports
from the collected air quality monitoring dataset.

Data Source:
    data/raw/air_quality_report.csv

Generated Outputs:
    outputs/reports/air_quality_report.txt
    outputs/reports/air_quality_report.pdf

Features:

* Dataset statistics
* AQI summary
* Pollution distribution
* Alert analysis
* Environmental assessment
* TXT export
* PDF export

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

from pathlib import Path
from datetime import datetime

import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from simulation.config.settings import (
    RAW_DATA_FILE
)

# ==========================================================
# OUTPUT PATHS
# ==========================================================

OUTPUT_DIR = Path("outputs/reports")

TXT_REPORT_PATH = (
    OUTPUT_DIR /
    "air_quality_report.txt"
)

PDF_REPORT_PATH = (
    OUTPUT_DIR /
    "air_quality_report.pdf"
)

# ==========================================================
# REPORT GENERATOR
# ==========================================================

class AirQualityReportGenerator:
    """
    Generate TXT and PDF reports from
    air quality monitoring datasets.
    """

    def __init__(
        self,
        data_file: str | Path = RAW_DATA_FILE
    ) -> None:

        self.data_file = Path(data_file)

        OUTPUT_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

    # ======================================================
    # DATA LOADING
    # ======================================================

    def load_dataset(
        self
    ) -> pd.DataFrame:

        if not self.data_file.exists():

            raise FileNotFoundError(
                f"Dataset not found: "
                f"{self.data_file}"
            )

        dataframe = pd.read_csv(
            self.data_file
        )

        if dataframe.empty:

            raise ValueError(
                "Dataset is empty."
            )

        return dataframe

    # ======================================================
    # DATASET STATISTICS
    # ======================================================

    def dataset_statistics(
        self
    ) -> dict:

        df = self.load_dataset()

        return {

            "records":
                len(df),

            "average_temperature":
                round(
                    df["temperature"].mean(),
                    2
                ),

            "average_humidity":
                round(
                    df["humidity"].mean(),
                    2
                ),

            "average_gas_ppm":
                round(
                    df["gas_ppm"].mean(),
                    2
                ),

            "average_aqi":
                round(
                    df["aqi"].mean(),
                    2
                ),

            "maximum_aqi":
                int(
                    df["aqi"].max()
                ),

            "minimum_aqi":
                int(
                    df["aqi"].min()
                ),

            "alert_events":
                int(
                    df["alert"].sum()
                )
        }

    # ======================================================
    # POLLUTION DISTRIBUTION
    # ======================================================

    def pollution_distribution(
        self
    ) -> dict:

        df = self.load_dataset()

        return (
            df["status"]
            .value_counts()
            .to_dict()
        )

    # ======================================================
    # ENVIRONMENTAL ASSESSMENT
    # ======================================================

    def environmental_assessment(
        self
    ) -> str:

        stats = (
            self.dataset_statistics()
        )

        average_aqi = (
            stats["average_aqi"]
        )

        if average_aqi <= 50:

            return (
                "Excellent air quality. "
                "Environmental conditions "
                "remained within safe limits."
            )

        elif average_aqi <= 100:

            return (
                "Moderate air quality. "
                "Minor fluctuations were observed "
                "but overall conditions remained acceptable."
            )

        elif average_aqi <= 200:

            return (
                "Poor air quality detected. "
                "Extended exposure may cause discomfort "
                "for sensitive individuals."
            )

        else:

            return (
                "Hazardous environmental conditions detected. "
                "Air quality remained elevated for a significant "
                "portion of the monitoring period."
            )

    # ======================================================
    # REPORT CONTENT
    # ======================================================

    def build_report_text(
        self
    ) -> str:

        stats = (
            self.dataset_statistics()
        )

        distribution = (
            self.pollution_distribution()
        )

        assessment = (
            self.environmental_assessment()
        )

        lines = [

            "=" * 60,
            "AIR QUALITY MONITORING REPORT",
            "=" * 60,

            "",

            f"Generated On : "
            f"{datetime.now()}",

            "",

            "DATASET SUMMARY",
            "-" * 40,

            f"Total Records           : "
            f"{stats['records']}",

            f"Average Temperature     : "
            f"{stats['average_temperature']} °C",

            f"Average Humidity        : "
            f"{stats['average_humidity']} %",

            f"Average Gas PPM         : "
            f"{stats['average_gas_ppm']}",

            f"Average AQI             : "
            f"{stats['average_aqi']}",

            f"Maximum AQI             : "
            f"{stats['maximum_aqi']}",

            f"Minimum AQI             : "
            f"{stats['minimum_aqi']}",

            f"Alert Events            : "
            f"{stats['alert_events']}",

            "",

            "POLLUTION DISTRIBUTION",
            "-" * 40
        ]

        for category, count in distribution.items():

            lines.append(
                f"{category:<20} : {count}"
            )

        lines.extend([

            "",

            "ENVIRONMENTAL ASSESSMENT",
            "-" * 40,

            assessment,

            "",

            "=" * 60,
            "END OF REPORT",
            "=" * 60

        ])

        return "\n".join(lines)

    # ======================================================
    # TXT REPORT
    # ======================================================

    def generate_txt_report(
        self
    ) -> Path:

        report_text = (
            self.build_report_text()
        )

        with open(
            TXT_REPORT_PATH,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                report_text
            )

        return TXT_REPORT_PATH

    # ======================================================
    # PDF REPORT
    # ======================================================

    def generate_pdf_report(
        self
    ) -> Path:

        report_text = (
            self.build_report_text()
        )

        document = (
            SimpleDocTemplate(
                str(PDF_REPORT_PATH)
            )
        )

        styles = (
            getSampleStyleSheet()
        )

        story = []

        title = Paragraph(
            "Air Quality Monitoring Report",
            styles["Title"]
        )

        story.append(title)

        story.append(
            Spacer(
                1,
                12
            )
        )

        for line in report_text.split("\n"):

            story.append(
                Paragraph(
                    line,
                    styles["BodyText"]
                )
            )

        story.append(
            PageBreak()
        )

        document.build(
            story
        )

        return PDF_REPORT_PATH

    # ======================================================
    # GENERATE ALL
    # ======================================================

    def generate_all_reports(
        self
    ) -> None:

        txt_file = (
            self.generate_txt_report()
        )

        pdf_file = (
            self.generate_pdf_report()
        )

        print("\nReports Generated Successfully")
        print("-" * 50)

        print(
            f"TXT Report : "
            f"{txt_file}"
        )

        print(
            f"PDF Report : "
            f"{pdf_file}"
        )

        print("-" * 50)


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:

    generator = (
        AirQualityReportGenerator()
    )

    generator.generate_all_reports()


if __name__ == "__main__":
    main()