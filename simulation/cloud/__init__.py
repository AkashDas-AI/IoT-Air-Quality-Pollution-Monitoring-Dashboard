"""
Cloud Communication Package Initialization.

This package contains all cloud connectivity and remote telemetry modules used
by the IoT-Based Air Quality & Pollution Monitoring Dashboard project.

The cloud layer is responsible for transmitting processed environmental data
from either the Python simulation engine or ESP32 hardware deployment to
external dashboards, IoT platforms, and cloud services.

The architecture is intentionally designed to mirror real-world IoT telemetry
pipelines where environmental measurements are collected, processed, and then
transmitted to remote monitoring systems for visualization, analytics, and
alerting.

Modules:

* cloud_client.py
    Handles HTTP communication with ThingSpeak and other cloud platforms.
    Responsible for payload construction, API requests, connection handling,
    response validation, and telemetry uploads.

Responsibilities:

* Cloud telemetry transmission
* HTTP request management
* API payload preparation
* ThingSpeak integration
* Connection validation
* Upload status monitoring
* Future MQTT integration support
* Future multi-cloud deployment support

Supported Platforms:

* ThingSpeak
* MQTT Brokers (Future Expansion)
* Node-RED (Future Expansion)
* Grafana + InfluxDB (Future Expansion)
* AWS IoT Core (Future Expansion)
* Azure IoT Hub (Future Expansion)

Benefits:

* Centralized cloud communication layer
* Separation of networking and business logic
* Easy migration between cloud providers
* Reusable telemetry upload architecture
* Cleaner simulation and firmware integration

System Workflow:

Sensor Data
      │
      ▼
AQI Processing
      │
      ▼
Cloud Client
      │
      ▼
HTTP Request
      │
      ▼
Cloud Dashboard
      │
      ▼
Visualization & Analytics

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard

Author:
Akash Das
"""

__version__ = "1.0.0"
__author__ = "Akash Das"