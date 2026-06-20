/*
==============================================================
AQI Calculation & Alert Logic Implementation
==============================================================

This module converts gas concentration values into AQI scores,
classifies air quality conditions, and determines whether
visual or audible alerts should be activated.

Responsibilities:

* Gas PPM → AQI Conversion
* Air Quality Classification
* Alert Evaluation
* LED Logic
* Buzzer Logic

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#include "aqi_logic.h"

// ==========================================================
// GLOBAL INSTANCE
// ==========================================================

AQIEngine AQI;

// ==========================================================
// AQI CALCULATION
// ==========================================================

int AQIEngine::calculateAQI(
    float gasPPM
)
{
    int aqi = 0;

    if (gasPPM <= AQI_GOOD_MAX_PPM)
    {
        aqi = map(
            (int)gasPPM,
            0,
            (int)AQI_GOOD_MAX_PPM,
            AQI_GOOD_MIN,
            AQI_GOOD_MAX
        );
    }

    else if (gasPPM <= AQI_MODERATE_MAX_PPM)
    {
        aqi = map(
            (int)gasPPM,
            (int)AQI_GOOD_MAX_PPM,
            (int)AQI_MODERATE_MAX_PPM,
            AQI_MODERATE_MIN,
            AQI_MODERATE_MAX
        );
    }

    else if (gasPPM <= AQI_POOR_MAX_PPM)
    {
        aqi = map(
            (int)gasPPM,
            (int)AQI_MODERATE_MAX_PPM,
            (int)AQI_POOR_MAX_PPM,
            AQI_POOR_MIN,
            AQI_POOR_MAX
        );
    }

    else
    {
        if (gasPPM > 1000)
        {
            gasPPM = 1000;
        }

        aqi = map(
            (int)gasPPM,
            400,
            1000,
            AQI_HAZARDOUS_MIN,
            AQI_HAZARDOUS_MAX
        );
    }

    return constrain(
        aqi,
        0,
        500
    );
}

// ==========================================================
// AIR QUALITY CLASSIFICATION
// ==========================================================

AirQualityStatus AQIEngine::classifyAirQuality(
    float gasPPM
)
{
    if (gasPPM <= AQI_GOOD_MAX_PPM)
    {
        return GOOD;
    }

    if (gasPPM <= AQI_MODERATE_MAX_PPM)
    {
        return MODERATE;
    }

    if (gasPPM <= AQI_POOR_MAX_PPM)
    {
        return POOR;
    }

    return HAZARDOUS;
}

// ==========================================================
// ALERT DECISION
// ==========================================================

bool AQIEngine::isAlertRequired(
    AirQualityStatus status
)
{
    return (
        status == POOR ||
        status == HAZARDOUS
    );
}

// ==========================================================
// STATUS STRING
// ==========================================================

const char* AQIEngine::getStatusText(
    AirQualityStatus status
)
{
    switch (status)
    {
        case GOOD:
            return "GOOD";

        case MODERATE:
            return "MODERATE";

        case POOR:
            return "POOR";

        case HAZARDOUS:
            return "HAZARDOUS";

        default:
            return "UNKNOWN";
    }
}

// ==========================================================
// GREEN LED
// ==========================================================

bool AQIEngine::shouldEnableGreenLED(
    AirQualityStatus status
)
{
    return (
        status == GOOD
    );
}

// ==========================================================
// YELLOW LED
// ==========================================================

bool AQIEngine::shouldEnableYellowLED(
    AirQualityStatus status
)
{
    return (
        status == MODERATE
    );
}

// ==========================================================
// RED LED
// ==========================================================

bool AQIEngine::shouldEnableRedLED(
    AirQualityStatus status
)
{
    return (
        status == POOR ||
        status == HAZARDOUS
    );
}

// ==========================================================
// BUZZER
// ==========================================================

bool AQIEngine::shouldActivateBuzzer(
    AirQualityStatus status
)
{
    return (
        status == POOR ||
        status == HAZARDOUS
    );
}

// ==========================================================
// COMPLETE ANALYSIS
// ==========================================================

AQIData AQIEngine::analyze(
    const SensorData& sensorData
)
{
    AQIData result;

    result.aqi =
        calculateAQI(
            sensorData.gasPPM
        );

    result.status =
        classifyAirQuality(
            sensorData.gasPPM
        );

    result.alert =
        isAlertRequired(
            result.status
        );

    result.greenLED =
        shouldEnableGreenLED(
            result.status
        );

    result.yellowLED =
        shouldEnableYellowLED(
            result.status
        );

    result.redLED =
        shouldEnableRedLED(
            result.status
        );

    result.buzzer =
        shouldActivateBuzzer(
            result.status
        );

#if ENABLE_SERIAL_DEBUG

    Serial.println();
    Serial.println(
        "========== AQI ANALYSIS =========="
    );

    Serial.print("Gas PPM : ");
    Serial.println(
        sensorData.gasPPM
    );

    Serial.print("AQI     : ");
    Serial.println(
        result.aqi
    );

    Serial.print("Status  : ");
    Serial.println(
        getStatusText(
            result.status
        )
    );

    Serial.print("Alert   : ");
    Serial.println(
        result.alert
            ? "TRUE"
            : "FALSE"
    );

    Serial.println(
        "=================================="
    );

#endif

    return result;
}

/*
==============================================================
AQI Mapping Used
==============================================================

Gas PPM      AQI Range

0 - 100      → 0 - 50
101 - 200    → 51 - 100
201 - 400    → 101 - 200
401 - 1000   → 201 - 500

==============================================================

LED Logic

GOOD
    Green LED

MODERATE
    Yellow LED

POOR
    Red LED + Buzzer

HAZARDOUS
    Red LED + Buzzer

==============================================================
*/