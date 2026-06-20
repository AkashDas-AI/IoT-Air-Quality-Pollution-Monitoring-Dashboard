"""
IoT-Based Air Quality & Pollution Monitoring Dashboard - Simulation Package.

This package contains all Python-based simulation modules used to emulate a
real-world IoT Air Quality & Pollution Monitoring System without requiring
physical sensors or embedded hardware.

The simulator acts as a virtual environmental monitoring node by generating
realistic air quality telemetry such as gas concentration, Air Quality Index
(AQI), temperature, humidity, pollution status, and alert conditions. The
generated data can be processed locally, logged into historical datasets,
visualized through dashboards, and transmitted to cloud platforms exactly as
an ESP32-based deployment would operate in production.

The architecture is intentionally designed to mirror industry-grade air quality
monitoring systems used in smart cities, industrial facilities, schools,
hospitals, environmental research programs, and public health initiatives.

Key Capabilities:

* Realistic air pollution simulation using environmental variability models
* AQI computation and pollution category classification
* Temperature and humidity generation with natural fluctuations
* Pollution spike event simulation for smoke and gas leakage scenarios
* Historical data logging to CSV datasets
* Cloud dashboard integration through HTTP APIs
* Real-time alert generation for unsafe pollution levels
* Dashboard-ready telemetry generation
* Hardware-independent testing and development

System Highlights:

* Modular and scalable package architecture
* Separation of simulation, analytics, logging, visualization, and cloud layers
* Consistent data model between simulator and ESP32 firmware
* Designed for ThingSpeak, Streamlit, MQTT, and future cloud platforms
* Config-driven thresholds and operational parameters
* Beginner-friendly while following industry-oriented design practices
* Supports both virtual simulation and real hardware deployment workflows

Difficulty Level:
Beginner → Intermediate → Advanced (Extendable)

Tech Stack:

* Python
* NumPy
* Pandas
* Streamlit
* Plotly
* Requests
* Python Dotenv
* Matplotlib
* ThingSpeak
* ESP32
* MQTT (Future Expansion)

Use Cases:

* Air Quality Monitoring Systems
* Smart City Environmental Monitoring
* Industrial Pollution Tracking
* School and Campus Air Monitoring
* Hospital Indoor Air Quality Monitoring
* IoT Coursework and Academic Projects
* Dashboard and Cloud Integration Demonstrations
* Environmental Data Analytics
* Embedded Systems Prototyping
* Virtual Hardware Simulation

Project Workflow:

Virtual Environmental Model
↓
Pollution Simulator
↓
AQI Calculation Engine
↓
Threshold Classification
↓
Alert Generation
↓
CSV Data Logging
↓
Cloud Dashboard Upload
↓
Visualization & Reporting

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

__version__ = "1.0.0"
__author__ = "Akash Das"
