# ESP32 Pin Mapping & Hardware Connection Guide

## Project

**IoT-Based Air Quality & Pollution Monitoring Dashboard**

This document provides the complete hardware wiring reference for the ESP32-based air quality monitoring system.

The system utilizes:

- ESP32 Development Board
- MQ135 Air Quality Sensor
- DHT22 Temperature & Humidity Sensor
- Green LED
- Yellow LED
- Red LED
- Active Buzzer

---

# System Architecture

```text
MQ135
   │
   ▼
ESP32
   │
   ├── AQI Calculation
   ├── Pollution Classification
   ├── Alert Evaluation
   │
   ├── LEDs
   ├── Buzzer
   └── ThingSpeak Cloud
```

---

# ESP32 Pin Mapping

## MQ135 Gas Sensor

| MQ135 Pin | ESP32 Pin | Description |
|------------|------------|-------------|
| VCC | 5V | Sensor Power |
| GND | GND | Common Ground |
| AO | GPIO34 | Analog Gas Reading |
| DO | Not Used | Digital Output Not Required |

### Purpose

The MQ135 sensor measures the concentration of harmful gases and airborne pollutants.

Measured Parameters:

- Smoke
- Ammonia
- Carbon Dioxide
- Benzene
- Airborne Contaminants

Output:

```text
0V → Clean Air
3.3V → High Pollution
```

---

## DHT22 Temperature & Humidity Sensor

| DHT22 Pin | ESP32 Pin | Description |
|------------|------------|-------------|
| VCC | 3.3V | Sensor Power |
| DATA | GPIO4 | Digital Data |
| GND | GND | Ground |

### Additional Component

Place:

```text
10 kΩ Pull-up Resistor
```

between:

```text
DATA
and
VCC
```

### Purpose

Measures:

- Ambient Temperature
- Relative Humidity

---

# LED Indicators

## Green LED

| LED Pin | ESP32 Pin |
|----------|------------|
| Anode (+) | GPIO18 |
| Cathode (-) | GND via 220Ω resistor |

### Status

```text
GOOD AIR QUALITY
AQI ≤ 50
```

---

## Yellow LED

| LED Pin | ESP32 Pin |
|----------|------------|
| Anode (+) | GPIO19 |
| Cathode (-) | GND via 220Ω resistor |

### Status

```text
MODERATE AIR QUALITY
AQI 51–100
```

---

## Red LED

| LED Pin | ESP32 Pin |
|----------|------------|
| Anode (+) | GPIO21 |
| Cathode (-) | GND via 220Ω resistor |

### Status

```text
POOR / HAZARDOUS AIR QUALITY
AQI > 100
```

---

# Active Buzzer

| Buzzer Pin | ESP32 Pin |
|------------|------------|
| VCC / Signal | GPIO22 |
| GND | GND |

### Status

Activated when:

```text
AQI > 100
```

Pollution Categories:

- Poor
- Hazardous

---

# AQI Category Mapping

| AQI Range | Category | LED | Buzzer |
|------------|------------|------|---------|
| 0 – 50 | Good | Green | OFF |
| 51 – 100 | Moderate | Yellow | OFF |
| 101 – 200 | Poor | Red | ON |
| 201 – 500 | Hazardous | Red | ON |

---

# ThingSpeak Field Mapping

| Field | Parameter |
|---------|------------|
| Field 1 | AQI |
| Field 2 | Temperature (°C) |
| Field 3 | Humidity (%) |
| Field 4 | Gas Concentration (PPM) |
| Field 5 | Pollution Status |
| Field 6 | Alert Status |

---

# Pollution Status Encoding

| Value | Status |
|---------|---------|
| 1 | Good |
| 2 | Moderate |
| 3 | Poor |
| 4 | Hazardous |

---

# Alert Status Encoding

| Value | Status |
|---------|---------|
| 0 | Safe |
| 1 | Alert |

---

# Complete Wiring Overview

```text
ESP32
│
├── GPIO34 → MQ135 AO
│
├── GPIO4  → DHT22 DATA
│
├── GPIO18 → Green LED
│
├── GPIO19 → Yellow LED
│
├── GPIO21 → Red LED
│
├── GPIO22 → Active Buzzer
│
├── 3.3V   → DHT22 VCC
│
├── 5V     → MQ135 VCC
│
└── GND    → Common Ground
```

---

# Future Expansion

The following sensors can be integrated later:

- MQ7 (Carbon Monoxide)
- MQ2 (Smoke Detection)
- PMS5003 (PM2.5 Monitoring)
- BMP280 (Pressure Monitoring)
- DS18B20 (Industrial Temperature Monitoring)

---

# Author

**Akash Das**

Project:
**IoT-Based Air Quality & Pollution Monitoring Dashboard**