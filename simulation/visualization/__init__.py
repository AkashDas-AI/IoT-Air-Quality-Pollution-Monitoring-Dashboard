"""
Visualization Package Initialization.

This package contains all visualization and monitoring utilities used by the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The visualization layer is responsible for transforming raw environmental
telemetry into human-readable charts, graphs, summaries, and monitoring
outputs that assist with analysis, debugging, reporting, and dashboard
development.

The initial implementation focuses on lightweight local visualization
capabilities for simulation testing, while maintaining compatibility with
future dashboard integrations such as Streamlit, Plotly, Grafana,
ThingSpeak, and other cloud-based analytics platforms.

Modules:

* visualizer.py
    Provides visualization utilities for displaying environmental telemetry,
    AQI trends, pollution classifications, and simulation statistics.

Responsibilities:

* Real-time telemetry visualization
* AQI monitoring
* Pollution trend analysis
* Simulation debugging displays
* Chart generation support
* Dashboard data preparation
* Environmental data inspection

Supported Outputs:

* Console-based monitoring
* Streamlit dashboards
* Plotly visualizations
* Historical trend charts
* AQI summaries
* Alert monitoring displays

Benefits:

* Cleaner separation of visualization logic
* Reusable charting utilities
* Easier debugging during simulation development
* Simplified dashboard integration
* Scalable architecture for future analytics features

System Workflow:

Simulation Engine
        │
        ▼
Data Processing
        │
        ▼
Visualization Layer
        │
        ├── Terminal Output
        ├── Streamlit Dashboard
        ├── Plotly Charts
        └── Reports
        │
        ▼
User Monitoring & Analysis

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"