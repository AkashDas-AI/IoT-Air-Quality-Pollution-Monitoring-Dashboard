"""
Streamlit Dashboard Package Initialization.

This package contains the complete Streamlit-based user interface for the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The Streamlit layer serves as the primary visualization platform, providing
interactive monitoring, historical analytics, reporting capabilities, and
environmental insights derived from simulated or real-world sensor data.

The dashboard is intentionally structured as a multi-page application to
mirror industry-grade monitoring systems used in smart cities, industrial
facilities, environmental research centers, and IoT deployments.

Pages:

* app.py
    Main dashboard entry point responsible for global configuration,
    navigation, layout initialization, and shared dashboard settings.

* pages/1_Live_Monitor.py
    Real-time environmental monitoring interface displaying current
    temperature, humidity, gas concentration, AQI, and alert status.

* pages/2_Historical_Analysis.py
    Historical analytics workspace providing trend analysis,
    filtering, aggregations, and interactive visualizations.

* pages/3_Report_Generator.py
    Reporting interface used for generating summaries,
    exporting datasets, and producing environmental reports.

Core Features:

* Real-time monitoring
* AQI visualization
* Historical trend analysis
* Interactive Plotly charts
* Pollution status tracking
* Alert monitoring
* Report generation
* CSV-based analytics

Supported Data Sources:

* Simulation Engine
* ESP32 Telemetry
* Local CSV Files
* ThingSpeak Cloud Data (Future Expansion)

Dashboard Workflow:

Environmental Data
        │
        ▼
CSV Storage
        │
        ▼
Streamlit Dashboard
        │
        ├── Live Monitoring
        ├── Historical Analysis
        ├── Report Generation
        └── Alert Tracking
        │
        ▼
User Insights

Benefits:

* Clean multi-page architecture
* Modular dashboard design
* Responsive user interface
* Easy integration with simulation modules
* Scalable for future cloud deployments

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"