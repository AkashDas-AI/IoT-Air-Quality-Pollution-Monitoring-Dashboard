"""
Core Simulation Package Initialization.

This package contains the primary business logic and simulation engines used by
the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The core layer is responsible for generating environmental telemetry,
calculating Air Quality Index (AQI) values, evaluating pollution severity,
and managing local data logging operations.

These modules form the computational backbone of both the virtual simulation
environment and the future embedded firmware implementation.

Modules:

* simulator.py
    Generates realistic environmental conditions including temperature,
    humidity, gas concentration, pollution spikes, and air quality trends.

* aqi_calculator.py
    Converts raw pollutant measurements into standardized AQI values and
    classifies environmental conditions into human-readable categories.

* logger.py
    Handles local data persistence, CSV report generation, and historical
    telemetry storage for analytics and dashboard visualization.

Core Responsibilities:

* Environmental telemetry generation
* Pollution event simulation
* AQI computation
* Pollution category classification
* Alert condition evaluation
* Historical data management
* Simulation orchestration support

System Architecture:

Environmental Model
        │
        ▼
Telemetry Generation
        │
        ▼
AQI Calculation
        │
        ▼
Category Classification
        │
        ▼
Alert Evaluation
        │
        ▼
Data Logging
        │
        ▼
Dashboard Visualization

Benefits:

* Modular architecture
* Separation of concerns
* Reusable business logic
* Easy integration with dashboards
* Consistent behavior across simulation and hardware deployments
* Simplified testing and debugging

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"