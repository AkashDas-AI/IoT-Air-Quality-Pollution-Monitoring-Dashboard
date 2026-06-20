/*
==============================================================
AQI Calculation & Alert Logic Interface
==============================================================

This module is responsible for transforming raw gas sensor
measurements into meaningful Air Quality Index (AQI) values
and pollution categories.

Responsibilities:

* Gas PPM → AQI Conversion
* Air Quality Classification
* Alert Detection
* LED State Determination
* Buzzer Trigger Decisions
* Safety Threshold Evaluation

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#ifndef AQI_LOGIC_H
#define AQI_LOGIC_H

#include <Arduino.h>

#include "config.h"
#include "sensors.h"

// ==========================================================
// AIR QUALITY RESULT STRUCTURE
// ==========================================================

struct AQIData
{
    int aqi;

    AirQualityStatus status;

    bool alert;

    bool greenLED;
    bool yellowLED;
    bool redLED;

    bool buzzer;
};

// ==========================================================
// AQI ENGINE CLASS
// ==========================================================

class AQIEngine
{
public:

    // ======================================================
    // AQI CALCULATION
    // ======================================================

    int calculateAQI(
        float gasPPM
    );

    // ======================================================
    // CLASSIFICATION
    // ======================================================

    AirQualityStatus classifyAirQuality(
        float gasPPM
    );

    // ======================================================
    // ALERT EVALUATION
    // ======================================================

    bool isAlertRequired(
        AirQualityStatus status
    );

    // ======================================================
    // STATUS TEXT
    // ======================================================

    const char* getStatusText(
        AirQualityStatus status
    );

    // ======================================================
    // COMPLETE ANALYSIS
    // ======================================================

    AQIData analyze(
        const SensorData& sensorData
    );

    // ======================================================
    // LED CONTROL HELPERS
    // ======================================================

    bool shouldEnableGreenLED(
        AirQualityStatus status
    );

    bool shouldEnableYellowLED(
        AirQualityStatus status
    );

    bool shouldEnableRedLED(
        AirQualityStatus status
    );

    // ======================================================
    // BUZZER CONTROL
    // ======================================================

    bool shouldActivateBuzzer(
        AirQualityStatus status
    );
};

// ==========================================================
// GLOBAL AQI ENGINE
// ==========================================================

extern AQIEngine AQI;

// ==========================================================
// AQI BREAKPOINTS
// ==========================================================

/*
AQI Categories Used
--------------------------------------------------

Good
AQI: 0 - 50

Moderate
AQI: 51 - 100

Poor
AQI: 101 - 200

Hazardous
AQI: 201 - 500

--------------------------------------------------
*/

// ==========================================================
// PPM BREAKPOINTS
// ==========================================================

const float AQI_GOOD_MAX_PPM =
    100.0;

const float AQI_MODERATE_MAX_PPM =
    200.0;

const float AQI_POOR_MAX_PPM =
    400.0;

const float AQI_HAZARDOUS_MIN_PPM =
    400.0;

// ==========================================================
// AQI RANGES
// ==========================================================

const int AQI_GOOD_MIN =
    0;

const int AQI_GOOD_MAX =
    50;

const int AQI_MODERATE_MIN =
    51;

const int AQI_MODERATE_MAX =
    100;

const int AQI_POOR_MIN =
    101;

const int AQI_POOR_MAX =
    200;

const int AQI_HAZARDOUS_MIN =
    201;

const int AQI_HAZARDOUS_MAX =
    500;

#endif

/*
==============================================================
Expected Processing Flow
==============================================================

Sensor Data
    │
    ▼
Gas Concentration (PPM)
    │
    ▼
AQI Calculation
    │
    ▼
Classification

Good
Moderate
Poor
Hazardous

    │
    ▼
Alert Decision
    │
    ├── LEDs
    ├── Buzzer
    └── Cloud Status

    ▼
ThingSpeak Upload

==============================================================
*/