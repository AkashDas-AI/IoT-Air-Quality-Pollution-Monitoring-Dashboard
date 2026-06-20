# ThingSpeak Channel Setup Guide

## Project

**IoT-Based Air Quality & Pollution Monitoring Dashboard**

This document explains how to configure a ThingSpeak cloud channel for receiving telemetry from the Python simulation engine and future ESP32 hardware deployment.

---

# 1. Create a ThingSpeak Account

1. Visit:

   https://thingspeak.mathworks.com

2. Sign Up / Sign In using a MathWorks account.

3. Open the ThingSpeak Dashboard.

---

# 2. Create a New Channel

Navigate to:

Channels → New Channel

Channel Name:

```text
IoT Air Quality Monitoring Dashboard
```

Description:

```text
Real-time air quality monitoring system using ESP32, MQ135,
DHT22, Python simulation, and ThingSpeak cloud analytics.
```

---

# 3. Configure Channel Fields

Enable the following fields:

| Field   | Name             | Description                            |
| ------- | ---------------- | -------------------------------------- |
| Field 1 | AQI              | Calculated Air Quality Index           |
| Field 2 | Temperature      | Temperature (°C)                       |
| Field 3 | Humidity         | Relative Humidity (%)                  |
| Field 4 | Gas PPM          | Simulated / Measured Gas Concentration |
| Field 5 | Pollution Status | Encoded Air Quality Category           |
| Field 6 | Alert Status     | Alert Trigger Status                   |

---

# 4. Pollution Status Encoding

ThingSpeak fields are numeric.

Store air quality categories using the following mapping:

| Air Quality | Encoded Value |
| ----------- | ------------- |
| Good        | 1             |
| Moderate    | 2             |
| Poor        | 3             |
| Hazardous   | 4             |

Example:

```text
Good      → 1
Moderate  → 2
Poor      → 3
Hazardous → 4
```

---

# 5. Alert Status Encoding

Store alert conditions using:

| Alert State | Value |
| ----------- | ----- |
| OFF         | 0     |
| ON          | 1     |

Example:

```text
No Alert → 0
Alert    → 1
```

---

# 6. Channel Metadata

Optional settings:

Tags:

```text
IoT
Air Quality
ESP32
MQ135
DHT22
Environmental Monitoring
ThingSpeak
Python
Streamlit
```

Location:

```text
India
```

---

# 7. Save Channel

Click:

```text
Save Channel
```

After creation, note the following:

```text
Channel ID
Write API Key
Read API Key
```

These values are required for cloud integration.

---

# 8. Update Project Environment Variables

Open:

```text
.env
```

Configure:

```env
THINGSPEAK_API_KEY=YOUR_WRITE_API_KEY
THINGSPEAK_CHANNEL_ID=YOUR_CHANNEL_ID
THINGSPEAK_BASE_URL=https://api.thingspeak.com/update
```

Example:

```env
THINGSPEAK_API_KEY=ABCDEF1234567890
THINGSPEAK_CHANNEL_ID=1234567
THINGSPEAK_BASE_URL=https://api.thingspeak.com/update
```

---

# 9. Data Upload Workflow

Python Simulator
↓
AQI Calculation
↓
CSV Logging
↓
ThingSpeak Client
↓
HTTP POST Request
↓
ThingSpeak Channel
↓
Cloud Dashboard Visualization

---

# 10. Verify Cloud Uploads

Run:

```powershell
python -m simulation.main
```

Expected output:

```text
[Cloud] Upload successful.
```

If uploads fail:

Check:

```text
API Key
Channel ID
Internet Connection
ThingSpeak Field Configuration
```

---

# 11. Expected Cloud Dashboard Metrics

The dashboard should display:

* AQI Trend
* Temperature Trend
* Humidity Trend
* Gas Concentration Trend
* Pollution Status History
* Alert Events

---

# 12. Future ESP32 Integration

The same ThingSpeak channel will later receive data from:

```text
ESP32
MQ135 Sensor
DHT22 Sensor
Buzzer
LED Indicators
```

No changes to the channel configuration will be required.

---

# Architecture

ESP32 / Python Simulator
│
▼
AQI Processing Engine
│
▼
ThingSpeak API
│
▼
ThingSpeak Cloud
│
▼
Dashboard Analytics
│
▼
User Monitoring

---

Author: Akash Das

Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
