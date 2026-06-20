# Project Architecture

## Project

**IoT-Based Air Quality & Pollution Monitoring Dashboard**

---

# 1. Introduction

The IoT-Based Air Quality & Pollution Monitoring Dashboard is an environmental monitoring platform designed to measure, analyze, visualize, and report air quality conditions using Internet of Things (IoT) technologies.

The system continuously collects environmental parameters such as temperature, humidity, gas concentration, and Air Quality Index (AQI). These measurements are processed locally, transmitted to cloud services, stored in historical datasets, and visualized through interactive dashboards.

The project has been designed with a modular architecture that supports both software-based simulation and real ESP32 hardware deployment.

---

# 2. System Objectives

The primary objectives of the project are:

* Monitor environmental conditions in real time
* Measure air pollution levels using gas sensors
* Calculate Air Quality Index (AQI)
* Generate alerts for unsafe conditions
* Upload telemetry to cloud platforms
* Provide dashboard-based monitoring
* Generate analytical reports
* Support future hardware expansion

---

# 3. High-Level Architecture

```text
                 ┌─────────────────────┐
                 │ Environmental Input │
                 └──────────┬──────────┘
                            │
                            ▼
              ┌───────────────────────────┐
              │ Air Quality Data Source   │
              │                           │
              │ • Python Simulator        │
              │ • ESP32 Hardware          │
              └──────────┬────────────────┘
                         │
                         ▼
            ┌─────────────────────────────┐
            │ AQI Calculation Engine      │
            └──────────┬──────────────────┘
                       │
                       ▼
            ┌─────────────────────────────┐
            │ Alert Classification Layer  │
            └──────────┬──────────────────┘
                       │
       ┌───────────────┼────────────────┐
       │               │                │
       ▼               ▼                ▼

┌────────────┐  ┌─────────────┐  ┌─────────────┐
│ CSV Logger │  │ ThingSpeak  │  │ Visualizer  │
└─────┬──────┘  └──────┬──────┘  └──────┬──────┘
      │                │                │
      ▼                ▼                ▼

┌────────────┐  ┌─────────────┐  ┌─────────────┐
│ Historical │  │ Cloud       │  │ Streamlit   │
│ Dataset    │  │ Dashboard   │  │ Dashboard   │
└─────┬──────┘  └─────────────┘  └──────┬──────┘
      │                                 │
      ▼                                 ▼

┌─────────────────────────────────────────┐
│ Reporting Engine (TXT / PDF Reports)    │
└─────────────────────────────────────────┘
```

---

# 4. System Layers

The project follows a layered architecture to improve scalability, maintainability, and code organization.

---

## Layer 1: Data Acquisition Layer

Responsible for collecting environmental information.

### Software Mode

Data is generated through:

* Temperature simulation
* Humidity simulation
* Gas concentration simulation
* Pollution event simulation

Module:

```text
simulation/core/simulator.py
```

### Hardware Mode

Data is collected from:

* MQ135 Gas Sensor
* DHT22 Temperature & Humidity Sensor

Modules:

```text
arduino_code/esp32_air_quality_monitor/
├── sensors.h
└── sensors.cpp
```

---

## Layer 2: Processing Layer

Responsible for converting raw sensor readings into meaningful environmental metrics.

Functions:

* AQI calculation
* Pollution classification
* Alert determination
* Threshold evaluation

Module:

```text
simulation/core/aqi_calculator.py
```

ESP32 Equivalent:

```text
aqi_logic.cpp
aqi_logic.h
```

---

## Layer 3: Data Storage Layer

Responsible for preserving telemetry for historical analysis.

Storage Format:

```text
CSV
```

Location:

```text
data/raw/air_quality_report.csv
```

Module:

```text
simulation/core/logger.py
```

Responsibilities:

* Dataset initialization
* Record insertion
* Historical retrieval
* Dataset statistics

---

## Layer 4: Cloud Communication Layer

Responsible for transmitting telemetry to remote cloud services.

Current Platform:

```text
ThingSpeak
```

Functions:

* Payload creation
* API communication
* Upload validation
* Error handling

Modules:

```text
simulation/cloud/cloud_client.py
```

ESP32 Equivalent:

```text
cloud.cpp
cloud.h
```

---

## Layer 5: Visualization Layer

Provides immediate visibility into environmental conditions.

Components:

### Terminal Visualizer

Module:

```text
simulation/visualization/visualizer.py
```

Functions:

* Live telemetry output
* Dataset summaries

### Streamlit Dashboard

Location:

```text
dashboard/streamlit/
```

Features:

* Live monitoring
* Historical analysis
* Report generation

---

## Layer 6: Reporting Layer

Responsible for generating professional project reports.

Module:

```text
simulation/reporting/report_generator.py
```

Outputs:

```text
outputs/reports/
├── air_quality_report.txt
└── air_quality_report.pdf
```

Generated Information:

* Dataset statistics
* AQI summaries
* Pollution distributions
* Alert counts
* Environmental assessments

---

# 5. AQI Classification Architecture

The project follows AQI-based environmental classification.

| AQI Range | Category  |
| --------- | --------- |
| 0 – 50    | Good      |
| 51 – 100  | Moderate  |
| 101 – 200 | Poor      |
| 201 – 500 | Hazardous |

Classification determines:

* Dashboard status
* Alert generation
* LED behavior
* Buzzer activation
* Cloud status reporting

---

# 6. Alert Management Architecture

The alert engine evaluates environmental conditions continuously.

Conditions:

```text
AQI > 100
```

Triggers:

* Alert flag
* Red LED
* Buzzer activation
* Dashboard warning
* Cloud alert transmission

---

# 7. Cloud Architecture

Current cloud implementation uses ThingSpeak.

Field Mapping:

| Field   | Parameter        |
| ------- | ---------------- |
| Field 1 | AQI              |
| Field 2 | Temperature      |
| Field 3 | Humidity         |
| Field 4 | Gas PPM          |
| Field 5 | Pollution Status |
| Field 6 | Alert Status     |

Communication Protocol:

```text
HTTP POST
```

Upload Frequency:

```text
15 seconds
```

---

# 8. Dashboard Architecture

The Streamlit dashboard consists of three modules.

### Live Monitor

Displays:

* Current AQI
* Temperature
* Humidity
* Gas concentration
* Alert status

---

### Historical Analysis

Displays:

* Time-series trends
* Pollution behavior
* Environmental analytics

---

### Report Generator

Allows users to:

* Generate reports
* Export datasets
* Review environmental summaries

---

# 9. Hardware Architecture

Target Hardware:

* ESP32 Dev Board
* MQ135 Gas Sensor
* DHT22 Sensor
* Green LED
* Yellow LED
* Red LED
* Active Buzzer

Documentation:

```text
circuit_diagram/
├── pin_mapping.md
├── wiring_diagram.png
└── ESP32_Air_Quality_Schematic.pdf
```

---

# 10. Scalability & Future Expansion

The architecture supports future additions such as:

### Sensors

* MQ2 Smoke Sensor
* MQ7 Carbon Monoxide Sensor
* PMS5003 PM2.5 Sensor
* BMP280 Pressure Sensor

### Cloud Platforms

* MQTT
* Node-RED
* AWS IoT Core
* Azure IoT Hub

### Dashboards

* Grafana
* Home Assistant
* Power BI

### Analytics

* Machine Learning Models
* AQI Forecasting
* Pollution Prediction
* Anomaly Detection

---

# 11. Technology Stack

## Programming

* Python
* C++

## Data Processing

* NumPy
* Pandas

## Visualization

* Streamlit
* Plotly
* Matplotlib

## Cloud

* ThingSpeak
* Requests

## Configuration

* Python Dotenv

## Reporting

* ReportLab

## Hardware

* ESP32
* MQ135
* DHT22

---

# 12. Conclusion

The IoT-Based Air Quality & Pollution Monitoring Dashboard provides a complete environmental monitoring ecosystem that combines simulation, embedded systems, cloud connectivity, dashboard visualization, and automated reporting.

The architecture has been intentionally designed to mirror real-world IoT deployments while remaining accessible for academic projects, portfolio development, and future industrial expansion.

---

**Author:** Akash Das

**Project:** IoT-Based Air Quality & Pollution Monitoring Dashboard
