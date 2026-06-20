/*
==============================================================
Sensor Interface Layer
==============================================================

This module provides a hardware abstraction layer for all
environmental sensors connected to the ESP32.

Responsibilities:

* DHT22 Temperature Reading
* DHT22 Humidity Reading
* MQ135 Analog Sampling
* ADC Voltage Conversion
* MQ135 Resistance Calculation
* MQ135 Calibration (R0)
* PPM Estimation
* Sensor Initialization
* Sensor Health Validation

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#ifndef SENSORS_H
#define SENSORS_H

#include <Arduino.h>
#include <DHT.h>

#include "config.h"

// ==========================================================
// SENSOR DATA STRUCTURE
// ==========================================================

struct SensorData
{
    float temperature;
    float humidity;

    int rawADC;
    float voltage;

    float resistance;
    float gasPPM;

    bool valid;
};

// ==========================================================
// SENSOR MANAGER CLASS
// ==========================================================

class SensorManager
{
private:

    DHT dht;

    float r0;

public:

    // ======================================================
    // CONSTRUCTOR
    // ======================================================

    SensorManager();

    // ======================================================
    // INITIALIZATION
    // ======================================================

    void begin();

    // ======================================================
    // DHT22 FUNCTIONS
    // ======================================================

    float readTemperature();

    float readHumidity();

    // ======================================================
    // MQ135 FUNCTIONS
    // ======================================================

    int readMQ135ADC();

    float calculateVoltage(
        int adcValue
    );

    float calculateResistance(
        float voltage
    );

    float calibrateR0(
        float sensorResistance
    );

    float calculatePPM(
        float sensorResistance
    );

    // ======================================================
    // SENSOR DATA ACQUISITION
    // ======================================================

    SensorData readAllSensors();

    // ======================================================
    // VALIDATION
    // ======================================================

    bool isValidReading(
        float value
    );

    // ======================================================
    // GETTERS
    // ======================================================

    float getR0() const;

    void setR0(
        float newR0
    );
};

// ==========================================================
// GLOBAL SENSOR OBJECT
// ==========================================================

extern SensorManager Sensors;

#endif

/*
==============================================================
Function Overview
==============================================================

begin()
    Initializes DHT22 and ADC subsystem.

readTemperature()
    Reads temperature in Celsius.

readHumidity()
    Reads relative humidity percentage.

readMQ135ADC()
    Reads raw ADC value from MQ135.

calculateVoltage()
    Converts ADC reading into voltage.

calculateResistance()
    Calculates MQ135 sensor resistance.

calibrateR0()
    Determines clean-air calibration factor.

calculatePPM()
    Converts resistance ratio into
    estimated gas concentration.

readAllSensors()
    Collects all telemetry into a single
    SensorData structure.

==============================================================
Expected Runtime Flow
==============================================================

ESP32
  │
  ▼
Read DHT22
  │
  ├── Temperature
  └── Humidity
  │
  ▼
Read MQ135 ADC
  │
  ▼
Voltage Conversion
  │
  ▼
Resistance Calculation
  │
  ▼
PPM Estimation
  │
  ▼
SensorData Structure
  │
  ▼
AQI Engine

==============================================================
*/