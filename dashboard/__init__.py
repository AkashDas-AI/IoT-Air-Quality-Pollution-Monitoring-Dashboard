"""
Dashboard Package Initialization.

This package contains all dashboard-related components used by the
IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The dashboard layer provides the user-facing interface responsible for
visualizing environmental telemetry, historical trends, pollution events,
AQI classifications, and generated reports.

The package is designed to support both local and cloud-based monitoring
workflows, allowing users to interact with air quality data through
modern analytical dashboards.

Subpackages:

* streamlit/
    Interactive web dashboard built using Streamlit.

Dashboard Responsibilities:

* Real-time environmental monitoring
* AQI visualization
* Historical data analytics
* Pollution trend exploration
* Report generation
* Alert status monitoring
* Data-driven decision support

Supported Data Sources:

* Python Simulation Engine
* ESP32 Hardware Deployment
* Local CSV Datasets
* ThingSpeak Cloud Platform
* Future MQTT Integrations

System Workflow:

Sensors / Simulator
        │
        ▼
Data Collection
        │
        ▼
CSV Storage
        │
        ▼
Dashboard Layer
        │
        ├── Live Monitoring
        ├── Historical Analysis
        ├── Report Generation
        └── Alert Visualization
        │
        ▼
User Insights

Benefits:

* Modular dashboard architecture
* Clean separation of frontend and backend logic
* Easy Streamlit page management
* Scalable for future dashboard enhancements
* Consistent integration with simulation and hardware systems

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"