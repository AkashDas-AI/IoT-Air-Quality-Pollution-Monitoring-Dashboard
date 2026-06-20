/*
==============================================================
Cloud Communication Interface
==============================================================

This module provides the networking abstraction layer used
to transmit environmental telemetry from the ESP32 to
ThingSpeak.

Responsibilities:

* WiFi Connection Management
* Automatic Reconnection
* ThingSpeak Payload Creation
* HTTP Data Upload
* Connection Health Monitoring
* Upload Status Reporting

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#ifndef CLOUD_H
#define CLOUD_H

#include <Arduino.h>
#include <WiFi.h>
#include <HTTPClient.h>

#include "config.h"
#include "sensors.h"
#include "aqi_logic.h"

// ==========================================================
// CLOUD RESPONSE STRUCTURE
// ==========================================================

struct CloudResponse
{
    bool success;

    int httpCode;

    String response;

    String message;
};

// ==========================================================
// CLOUD CLIENT
// ==========================================================

class CloudClient
{
private:

    bool connected;

public:

    // ======================================================
    // CONSTRUCTOR
    // ======================================================

    CloudClient();

    // ======================================================
    // WIFI MANAGEMENT
    // ======================================================

    void begin();

    bool connectWiFi();

    bool isWiFiConnected();

    void reconnectWiFi();

    String getIPAddress();

    // ======================================================
    // PAYLOAD GENERATION
    // ======================================================

    String buildURL(
        const SensorData& sensorData,
        const AQIData& aqiData
    );

    // ======================================================
    // THINGSPEAK COMMUNICATION
    // ======================================================

    CloudResponse upload(
        const SensorData& sensorData,
        const AQIData& aqiData
    );

    // ======================================================
    // INFORMATION
    // ======================================================

    void printConnectionInfo();
};

// ==========================================================
// GLOBAL CLOUD OBJECT
// ==========================================================

extern CloudClient Cloud;

#endif

/*
==============================================================
ThingSpeak Field Mapping
==============================================================

Field 1 → AQI

Field 2 → Temperature

Field 3 → Humidity

Field 4 → Gas PPM

Field 5 → Pollution Status

    Good      = 1
    Moderate  = 2
    Poor      = 3
    Hazardous = 4

Field 6 → Alert Status

    Safe  = 0
    Alert = 1

==============================================================
Expected Runtime Flow
==============================================================

ESP32
 │
 ▼
Read Sensors
 │
 ▼
Calculate AQI
 │
 ▼
Create Payload
 │
 ▼
HTTP POST Request
 │
 ▼
ThingSpeak Cloud
 │
 ▼
Dashboard Visualization

==============================================================
Network Libraries
==============================================================

WiFi.h
HTTPClient.h

==============================================================
*/