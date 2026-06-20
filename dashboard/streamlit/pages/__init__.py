"""
Dashboard Pages Package Initialization.

This package contains all Streamlit dashboard pages used by the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The pages are organized using Streamlit's multi-page architecture,
allowing users to navigate between different analytical modules
through a unified dashboard interface.

Pages:

* 1_Live_Monitor.py
    Real-time environmental monitoring dashboard displaying
    current telemetry, AQI status, pollution alerts, and
    sensor readings.

* 2_Historical_Analysis.py
    Historical analytics workspace providing trend analysis,
    statistical summaries, filtering tools, and interactive
    visualizations.

* 3_Report_Generator.py
    Reporting interface for generating summaries, exporting
    datasets, and creating environmental monitoring reports.

Objectives:

* Separate dashboard responsibilities into dedicated pages
* Improve maintainability and scalability
* Support modular feature development
* Provide a clean user experience

Dashboard Navigation Flow:

Home Dashboard
        │
        ▼
Pages
        │
        ├── Live Monitor
        ├── Historical Analysis
        └── Report Generator

Benefits:

* Cleaner project structure
* Easier page maintenance
* Improved code organization
* Better scalability for future dashboard modules

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"