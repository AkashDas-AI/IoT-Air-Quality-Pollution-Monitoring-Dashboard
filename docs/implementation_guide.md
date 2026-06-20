# Implementation Guide

## Project

**IoT-Based Air Quality & Pollution Monitoring Dashboard**

---

# Introduction

This document provides a complete implementation walkthrough for the IoT-Based Air Quality & Pollution Monitoring Dashboard.

The project was designed to simulate and monitor environmental conditions by collecting air quality data, calculating Air Quality Index (AQI), generating alerts, uploading telemetry to cloud platforms, visualizing trends through dashboards, and producing analytical reports.

The implementation supports both:

- Python-based simulation
- ESP32-based hardware deployment

---

# System Requirements

## Hardware Requirements

### Minimum Hardware

- Computer/Laptop
- Internet Connection

### Optional IoT Hardware

- ESP32 Development Board
- MQ135 Air Quality Sensor
- DHT22 Temperature & Humidity Sensor
- Active Buzzer
- Green LED
- Yellow LED
- Red LED
- Jumper Wires
- Breadboard

---

## Software Requirements

### Operating Systems

- Windows 10/11
- Ubuntu Linux
- macOS

### Programming Environment

- Python 3.10+
- Visual Studio Code

### Python Libraries

- NumPy
- Pandas
- Streamlit
- Plotly
- Requests
- Python Dotenv
- Matplotlib
- ReportLab

---

# Project Setup

---

## Step 1: Clone Repository

```bash
git clone <repository-url>
cd IoT-Air-Quality-Pollution-Monitoring-Dashboard
```

---

## Step 2: Create Virtual Environment

### Windows

```powershell
python -m venv venv
```

---

## Step 3: Activate Virtual Environment

### PowerShell

```powershell
venv\Scripts\Activate.ps1
```

### Git Bash

```bash
source venv/Scripts/activate
```

---

## Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

Verify installation:

```powershell
pip list
```

---

# Environment Configuration

---

## Step 5: Configure Environment Variables

Create:

```text
.env
```

based on:

```text
.env.example
```

Example:

```env
THINGSPEAK_API_KEY=YOUR_API_KEY
THINGSPEAK_CHANNEL_ID=YOUR_CHANNEL_ID

SIMULATION_INTERVAL_SECONDS=5
CLOUD_UPLOAD_INTERVAL_SECONDS=15
```

---

# ThingSpeak Setup

---

## Step 6: Create ThingSpeak Channel

Create a free account at ThingSpeak.

Create a channel with the following fields:

| Field | Description |
|---------|------------|
| Field 1 | AQI |
| Field 2 | Temperature |
| Field 3 | Humidity |
| Field 4 | Gas PPM |
| Field 5 | Pollution Status |
| Field 6 | Alert Status |

---

## Step 7: Obtain API Credentials

Copy:

```text
Write API Key
Channel ID
```

Add them to:

```env
.env
```

---

# Running the Simulation

---

## Step 8: Start the Simulator

Run:

```powershell
python -m simulation.main
```

Expected output:

```text
Simulation Runtime Started
```

Example:

```text
Temp: 27.5 °C
Humidity: 61 %
Gas: 245 PPM
AQI: 122
Status: Poor
Alert: True
```

---

## Step 9: Allow Data Collection

Allow the simulator to generate readings.

Recommended:

```text
50 – 100 records
```

or more.

---

## Step 10: Stop Simulation

Press:

```text
CTRL + C
```

Expected output:

```text
Simulation Stopped
```

The system will automatically:

- Print dataset summary
- Generate TXT report
- Generate PDF report

---

# Data Logging

The simulator stores readings in:

```text
data/raw/air_quality_report.csv
```

Example:

```csv
timestamp,temperature,humidity,gas_ppm,aqi,status,alert
2026-06-20 10:15:00,28.2,61.4,180.6,90,Moderate,False
```

---

# Cloud Integration

---

## Step 11: Verify Cloud Upload

During execution:

```text
[Cloud] Upload successful.
```

indicates successful ThingSpeak communication.

---

## Step 12: Verify Dashboard

Open your ThingSpeak channel.

Expected visualizations:

- AQI
- Temperature
- Humidity
- Gas PPM
- Pollution Status
- Alert Status

---

# Report Generation

---

## Automatic Report Generation

When simulation stops:

```text
CTRL + C
```

reports are generated automatically.

Location:

```text
outputs/reports/
```

Files:

```text
air_quality_report.txt
air_quality_report.pdf
```

---

## Manual Report Generation

Run:

```powershell
python -m simulation.reporting.report_generator
```

---

# Streamlit Dashboard Setup

---

## Step 13: Launch Dashboard

Run:

```powershell
streamlit run dashboard/streamlit/app.py
```

---

## Step 14: Open Browser

Navigate to:

```text
http://localhost:8501
```

---

# Dashboard Pages

---

## Live Monitor

Displays:

- Current AQI
- Temperature
- Humidity
- Gas Concentration
- Pollution Status
- Alert State

---

## Historical Analysis

Displays:

- AQI Trend
- Temperature Trend
- Humidity Trend
- Gas Trend
- Statistical Analytics

---

## Report Generator

Provides access to:

- TXT Reports
- PDF Reports
- Dataset Information

---

# ESP32 Hardware Deployment

---

## Step 15: Open Arduino IDE

Install:

- ESP32 Board Package
- DHT Sensor Library

---

## Step 16: Open Firmware

Navigate to:

```text
arduino_code/
└── esp32_air_quality_monitor/
```

Open:

```text
esp32_air_quality_monitor.ino
```

---

## Step 17: Configure Credentials

Update:

```cpp
WIFI_SSID
WIFI_PASSWORD
THINGSPEAK_API_KEY
```

inside:

```cpp
config.h
```

---

## Step 18: Upload Firmware

Connect ESP32.

Select:

```text
Board:
ESP32 Dev Module
```

Upload code.

---

## Step 19: Verify Serial Monitor

Expected output:

```text
WiFi Connected
ThingSpeak Upload Successful
AQI: 135
Status: Poor
```

---

# Circuit Verification

Reference:

```text
circuit_diagram/
├── pin_mapping.md
├── wiring_diagram.png
└── ESP32_Air_Quality_Schematic.pdf
```

Verify:

- MQ135 connections
- DHT22 connections
- LEDs
- Buzzer
- Power rails

before powering the circuit.

---

# Project Workflow

```text
Environmental Data
        │
        ▼

MQ135 + DHT22
        │
        ▼

ESP32 / Simulator
        │
        ▼

AQI Engine
        │
        ▼

Classification Layer
        │
        ▼

Alert Detection
        │
        ▼

CSV Logger
        │
        ▼

ThingSpeak Cloud
        │
        ▼

Streamlit Dashboard
        │
        ▼

TXT / PDF Reports
```

---

# Generated Outputs

## Raw Dataset

```text
data/raw/air_quality_report.csv
```

---

## Reports

```text
outputs/reports/
├── air_quality_report.txt
└── air_quality_report.pdf
```

---

## Dashboard Visualizations

```text
ThingSpeak Dashboard
Streamlit Dashboard
```

---

# Troubleshooting

---

## ThingSpeak Upload Failed

Check:

```env
THINGSPEAK_API_KEY
```

and internet connectivity.

---

## Dashboard Empty

Verify:

```text
data/raw/air_quality_report.csv
```

contains records.

---

## Reports Not Generated

Run:

```powershell
python -m simulation.reporting.report_generator
```

---

## Streamlit Not Found

Install:

```powershell
pip install streamlit
```

---

# Future Enhancements

Potential improvements include:

- MQTT Integration
- Node-RED Dashboards
- AWS IoT Core
- Azure IoT Hub
- PM2.5 Monitoring
- AQI Forecasting
- Machine Learning Models
- Mobile Applications
- Predictive Pollution Analytics

---

# Conclusion

This implementation demonstrates a complete end-to-end IoT environmental monitoring solution incorporating simulation, embedded systems, cloud communication, dashboard visualization, and automated reporting. The modular architecture allows the project to be used for academic learning, portfolio development, industrial prototyping, and future smart-city deployments.

---

**Author:** Akash Das

**Project:** IoT-Based Air Quality & Pollution Monitoring Dashboard