/*
==============================================================
IoT-Based Air Quality & Pollution Monitoring Dashboard
ESP32 Main Firmware

This is the primary firmware entry point for the project.

Responsibilities:

* Initialize sensors
* Initialize WiFi
* Initialize cloud services
* Read environmental telemetry
* Calculate AQI
* Control LEDs
* Control buzzer
* Upload data to ThingSpeak
* Execute non-blocking scheduling using millis()

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#include "config.h"
#include "sensors.h"
#include "aqi_logic.h"
#include "cloud.h"

// ==========================================================
// GLOBAL VARIABLES
// ==========================================================

SensorData sensorData;
AQIData aqiData;

// ==========================================================
// TIMERS
// ==========================================================

unsigned long lastSensorReadTime = 0;

unsigned long lastCloudUploadTime = 0;

unsigned long lastAlertCheckTime = 0;

// ==========================================================
// LED CONTROL
// ==========================================================

void updateLEDs(
    const AQIData& result
)
{
    digitalWrite(
        GREEN_LED_PIN,
        result.greenLED
            ? LED_ON
            : LED_OFF
    );

    digitalWrite(
        YELLOW_LED_PIN,
        result.yellowLED
            ? LED_ON
            : LED_OFF
    );

    digitalWrite(
        RED_LED_PIN,
        result.redLED
            ? LED_ON
            : LED_OFF
    );
}

// ==========================================================
// BUZZER CONTROL
// ==========================================================

void updateBuzzer(
    const AQIData& result
)
{
    if (result.buzzer)
    {
        tone(
            BUZZER_PIN,
            BUZZER_FREQUENCY
        );
    }
    else
    {
        noTone(
            BUZZER_PIN
        );
    }
}

// ==========================================================
// SERIAL OUTPUT
// ==========================================================

void printTelemetry()
{
#if ENABLE_SERIAL_DEBUG

    Serial.println();
    Serial.println(
        "========================================"
    );

    Serial.println(
        "AIR QUALITY MONITOR"
    );

    Serial.println(
        "========================================"
    );

    Serial.print(
        "Temperature : "
    );

    Serial.print(
        sensorData.temperature
    );

    Serial.println(
        " C"
    );

    Serial.print(
        "Humidity    : "
    );

    Serial.print(
        sensorData.humidity
    );

    Serial.println(
        " %"
    );

    Serial.print(
        "Gas PPM     : "
    );

    Serial.println(
        sensorData.gasPPM
    );

    Serial.print(
        "AQI         : "
    );

    Serial.println(
        aqiData.aqi
    );

    Serial.print(
        "Status      : "
    );

    Serial.println(
        AQI.getStatusText(
            aqiData.status
        )
    );

    Serial.print(
        "Alert       : "
    );

    Serial.println(
        aqiData.alert
            ? "TRUE"
            : "FALSE"
    );

    Serial.println(
        "========================================"
    );

#endif
}

// ==========================================================
// SENSOR TASK
// ==========================================================

void processSensors()
{
    sensorData =
        Sensors.readAllSensors();

    if (!sensorData.valid)
    {
#if ENABLE_SERIAL_DEBUG

        Serial.println(
            "[Warning] Invalid sensor reading."
        );

#endif

        return;
    }

    aqiData =
        AQI.analyze(
            sensorData
        );

    printTelemetry();
}

// ==========================================================
// ALERT TASK
// ==========================================================

void processAlerts()
{
    updateLEDs(
        aqiData
    );

    updateBuzzer(
        aqiData
    );
}

// ==========================================================
// CLOUD TASK
// ==========================================================

void processCloudUpload()
{
    CloudResponse result =
        Cloud.upload(
            sensorData,
            aqiData
        );

#if ENABLE_SERIAL_DEBUG

    Serial.println();

    Serial.println(
        "----- CLOUD STATUS -----"
    );

    Serial.print(
        "Success : "
    );

    Serial.println(
        result.success
            ? "TRUE"
            : "FALSE"
    );

    Serial.print(
        "Message : "
    );

    Serial.println(
        result.message
    );

    Serial.println(
        "------------------------"
    );

#endif
}

// ==========================================================
// SETUP
// ==========================================================

void setup()
{
    Serial.begin(
        SERIAL_BAUD_RATE
    );

    delay(1000);

    Serial.println();
    Serial.println(
        "========================================"
    );

    Serial.println(
        "IoT-Based Air Quality & Pollution Monitoring Dashboard"
    );

    Serial.println(
        "ESP32 Firmware Started"
    );

    Serial.println(
        "========================================"
    );

    // ======================================================
    // GPIO CONFIGURATION
    // ======================================================

    pinMode(
        GREEN_LED_PIN,
        OUTPUT
    );

    pinMode(
        YELLOW_LED_PIN,
        OUTPUT
    );

    pinMode(
        RED_LED_PIN,
        OUTPUT
    );

    pinMode(
        BUZZER_PIN,
        OUTPUT
    );

    // ======================================================
    // INITIAL STATES
    // ======================================================

    digitalWrite(
        GREEN_LED_PIN,
        LOW
    );

    digitalWrite(
        YELLOW_LED_PIN,
        LOW
    );

    digitalWrite(
        RED_LED_PIN,
        LOW
    );

    noTone(
        BUZZER_PIN
    );

    // ======================================================
    // SENSOR INITIALIZATION
    // ======================================================

    Sensors.begin();

    // ======================================================
    // WIFI / CLOUD INITIALIZATION
    // ======================================================

    Cloud.begin();

    Cloud.printConnectionInfo();

    // ======================================================
    // INITIAL SENSOR READ
    // ======================================================

    processSensors();

    processAlerts();
}

// ==========================================================
// MAIN LOOP
// ==========================================================

void loop()
{
    unsigned long currentTime =
        millis();

    // ======================================================
    // SENSOR POLLING
    // ======================================================

    if (
        currentTime -
        lastSensorReadTime >=
        SENSOR_INTERVAL_MS
    )
    {
        lastSensorReadTime =
            currentTime;

        processSensors();
    }

    // ======================================================
    // ALERT MANAGEMENT
    // ======================================================

    if (
        currentTime -
        lastAlertCheckTime >=
        ALERT_INTERVAL_MS
    )
    {
        lastAlertCheckTime =
            currentTime;

        processAlerts();
    }

    // ======================================================
    // CLOUD UPLOAD
    // ======================================================

    if (
        currentTime -
        lastCloudUploadTime >=
        CLOUD_INTERVAL_MS
    )
    {
        lastCloudUploadTime =
            currentTime;

        processCloudUpload();
    }
}

/*
==============================================================
Execution Flow
==============================================================

setup()
│
├── Initialize GPIO
├── Initialize Sensors
├── Initialize WiFi
├── Initialize ThingSpeak
└── First Sensor Read

loop()
│
├── Every 5 sec
│   └── Read Sensors
│
├── Every 1 sec
│   └── Update Alerts
│
└── Every 15 sec
    └── Upload to ThingSpeak

==============================================================
LED Logic
==============================================================

GOOD
    Green LED

MODERATE
    Yellow LED

POOR
    Red LED + Buzzer

HAZARDOUS
    Red LED + Buzzer

==============================================================
ThingSpeak Fields
==============================================================

Field 1 → AQI

Field 2 → Temperature

Field 3 → Humidity

Field 4 → Gas PPM

Field 5 → Pollution Status

Field 6 → Alert Status

==============================================================
*/