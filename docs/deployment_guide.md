# Deployment Guide

## Project

**IoT-Based Air Quality & Pollution Monitoring Dashboard**

---

# Overview

This document provides deployment instructions for all supported project environments.

The project can be deployed in multiple configurations:

1. Local Simulation Deployment
2. Streamlit Dashboard Deployment
3. ThingSpeak Cloud Deployment
4. ESP32 Hardware Deployment
5. GitHub Portfolio Deployment

Each deployment option serves a different purpose and can be used independently or together.

---

# Deployment Architecture

```text
                 ┌─────────────────────┐
                 │   Data Generation   │
                 └──────────┬──────────┘
                            │
          ┌─────────────────┼─────────────────┐
          │                                   │
          ▼                                   ▼

 ┌─────────────────┐               ┌─────────────────┐
 │ Python Simulator │               │ ESP32 Hardware  │
 └────────┬────────┘               └────────┬────────┘
          │                                 │
          └──────────────┬──────────────────┘
                         │
                         ▼

               ┌─────────────────┐
               │ AQI Processing  │
               └────────┬────────┘
                        │
         ┌──────────────┼──────────────┐
         │              │              │
         ▼              ▼              ▼

 ┌────────────┐ ┌────────────┐ ┌────────────┐
 │ CSV Logger │ │ThingSpeak  │ │ Streamlit  │
 └────────────┘ └────────────┘ └────────────┘
```

---

# Deployment Option 1

# Local Simulation Deployment

This deployment mode runs the complete environmental monitoring system without requiring physical hardware.

---

## Requirements

### Software

- Python 3.10+
- Visual Studio Code
- Git

### Libraries

Installed through:

```powershell
pip install -r requirements.txt
```

---

## Setup

Clone repository:

```bash
git clone <repository-url>
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
```

Create virtual environment:

```powershell
python -m venv venv
```

Activate environment:

```powershell
venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

---

## Run Simulation

```powershell
python -m simulation.main
```

Expected output:

```text
Simulation Runtime Started
```

---

## Stop Simulation

```text
CTRL + C
```

Generated outputs:

```text
data/raw/air_quality_report.csv

outputs/reports/
├── air_quality_report.txt
└── air_quality_report.pdf
```

---

# Deployment Option 2

# Streamlit Dashboard Deployment

This deployment provides a local web dashboard for monitoring air quality data.

---

## Start Dashboard

From project root:

```powershell
streamlit run dashboard/streamlit/app.py
```

Expected output:

```text
Local URL:
http://localhost:8501
```

Open browser:

```text
http://localhost:8501
```

---

## Dashboard Features

### Live Monitor

Displays:

- AQI
- Temperature
- Humidity
- Gas Concentration
- Pollution Status
- Alert Status

---

### Historical Analysis

Displays:

- AQI Trends
- Environmental Statistics
- Time-Series Visualizations

---

### Report Generator

Provides access to:

- TXT Reports
- PDF Reports

---

# Deployment Option 3

# ThingSpeak Cloud Deployment

ThingSpeak provides cloud storage and visualization for IoT telemetry.

---

## Create Account

Create a free account at:

```text
https://thingspeak.mathworks.com
```

---

## Create Channel

Create fields:

| Field | Description |
|---------|------------|
| Field 1 | AQI |
| Field 2 | Temperature |
| Field 3 | Humidity |
| Field 4 | Gas PPM |
| Field 5 | Pollution Status |
| Field 6 | Alert Status |

---

## Configure Environment Variables

Create:

```text
.env
```

Example:

```env
THINGSPEAK_API_KEY=YOUR_API_KEY
THINGSPEAK_CHANNEL_ID=YOUR_CHANNEL_ID

SIMULATION_INTERVAL_SECONDS=5
CLOUD_UPLOAD_INTERVAL_SECONDS=15
```

---

## Verify Upload

Run simulation:

```powershell
python -m simulation.main
```

Expected:

```text
[Cloud] Upload successful.
```

Verify data appears inside ThingSpeak.

---

# Deployment Option 4

# ESP32 Hardware Deployment

Deploy the system using real sensors and an ESP32 development board.

---

## Hardware Components

### Controller

- ESP32 Dev Board

### Sensors

- MQ135 Air Quality Sensor
- DHT22 Temperature & Humidity Sensor

### Indicators

- Green LED
- Yellow LED
- Red LED
- Active Buzzer

---

## Required Software

### Arduino IDE

Download:

```text
https://www.arduino.cc
```

---

## Install ESP32 Board Package

Arduino IDE:

```text
File
→ Preferences
→ Additional Board URLs
```

Add:

```text
https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
```

Install:

```text
ESP32 by Espressif Systems
```

---

## Install Libraries

Install:

```text
DHT Sensor Library
Adafruit Unified Sensor
WiFi
HTTPClient
```

---

## Configure Credentials

Open:

```text
arduino_code/
└── esp32_air_quality_monitor/
```

Edit:

```cpp
config.h
```

Update:

```cpp
WIFI_SSID
WIFI_PASSWORD
THINGSPEAK_API_KEY
```

---

## Upload Firmware

Connect ESP32.

Select:

```text
Board:
ESP32 Dev Module
```

Upload:

```text
esp32_air_quality_monitor.ino
```

---

## Verify Operation

Open Serial Monitor.

Expected:

```text
WiFi Connected

AQI: 152
Status: Poor

ThingSpeak Upload Successful
```

---

# Deployment Option 5

# GitHub Portfolio Deployment

This deployment is intended for project showcase and recruiter visibility.

---

## Repository Preparation

Ensure:

```text
README.md
LICENSE
requirements.txt
.gitignore
```

exist.

---

## Remove Sensitive Information

Never upload:

```text
.env
```

Verify:

```text
.gitignore
```

contains:

```text
.env
venv/
__pycache__/
.pio/
```

---

## Commit Project

```bash
git add .
git commit -m "Complete IoT Air Quality Monitoring Dashboard"
```

---

## Push to GitHub

```bash
git branch -M main
git remote add origin <repository-url>
git push -u origin main
```

---

# Production Considerations

For real-world deployment:

---

## Security

Store secrets securely:

```text
API Keys
WiFi Credentials
Cloud Tokens
```

Never hardcode sensitive values.

---

## Reliability

Add:

- Watchdog Timers
- Automatic Reconnection Logic
- Sensor Validation
- Error Logging

---

## Scalability

Future upgrades:

- MQTT
- AWS IoT Core
- Azure IoT Hub
- Node-RED
- Grafana

---

# Generated Project Outputs

## Dataset

```text
data/raw/
└── air_quality_report.csv
```

---

## Reports

```text
outputs/reports/
├── air_quality_report.txt
└── air_quality_report.pdf
```

---

## Circuit Documentation

```text
circuit_diagram/
├── pin_mapping.md
├── wiring_diagram.png
└── ESP32_Air_Quality_Schematic.pdf
```

---

## Dashboard

```text
dashboard/streamlit/
```

---

# Deployment Checklist

## Local Simulation

- [ ] Python Installed
- [ ] Dependencies Installed
- [ ] Simulation Running
- [ ] CSV Generated

---

## ThingSpeak

- [ ] Channel Created
- [ ] API Key Added
- [ ] Cloud Upload Successful

---

## Dashboard

- [ ] Streamlit Installed
- [ ] Dashboard Running
- [ ] Visualizations Displaying

---

## Reporting

- [ ] TXT Report Generated
- [ ] PDF Report Generated

---

## ESP32

- [ ] Firmware Uploaded
- [ ] Sensors Connected
- [ ] WiFi Connected
- [ ] Cloud Upload Working

---

# Conclusion

The IoT-Based Air Quality & Pollution Monitoring Dashboard supports deployment across simulation environments, cloud platforms, web dashboards, and embedded hardware systems. The modular architecture ensures easy testing, future scalability, and seamless transition from software simulation to real-world IoT deployment.

---

**Author:** Akash Das

**Project:** IoT-Based Air Quality & Pollution Monitoring Dashboard