/*
==============================================================
Sensor Implementation Layer
==============================================================

This module contains all hardware interaction logic for:

* DHT22 Temperature Sensor
* DHT22 Humidity Sensor
* MQ135 Gas Sensor

Responsibilities:

* Sensor initialization
* Raw ADC acquisition
* Voltage conversion
* Resistance calculation
* MQ135 calibration
* Gas concentration estimation
* Sensor validation

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#include "sensors.h"

#include <math.h>

// ==========================================================
// GLOBAL INSTANCE
// ==========================================================

SensorManager Sensors;

// ==========================================================
// CONSTRUCTOR
// ==========================================================

SensorManager::SensorManager()
    : dht(DHT_PIN, DHT_TYPE),
      r0(DEFAULT_R0)
{
}

// ==========================================================
// INITIALIZATION
// ==========================================================

void SensorManager::begin()
{
    dht.begin();

    analogReadResolution(12);

#if ENABLE_SERIAL_DEBUG

    Serial.println();
    Serial.println(
        "[Sensors] Initialization Complete"
    );

#endif
}

// ==========================================================
// TEMPERATURE
// ==========================================================

float SensorManager::readTemperature()
{
    float temperature =
        dht.readTemperature();

    if (isnan(temperature))
    {
        return -999.0;
    }

    return temperature;
}

// ==========================================================
// HUMIDITY
// ==========================================================

float SensorManager::readHumidity()
{
    float humidity =
        dht.readHumidity();

    if (isnan(humidity))
    {
        return -999.0;
    }

    return humidity;
}

// ==========================================================
// MQ135 ADC
// ==========================================================

int SensorManager::readMQ135ADC()
{
    return analogRead(
        MQ135_ANALOG_PIN
    );
}

// ==========================================================
// ADC TO VOLTAGE
// ==========================================================

float SensorManager::calculateVoltage(
    int adcValue
)
{
    return (
        (float)adcValue /
        ADC_RESOLUTION
    ) * ADC_REFERENCE_VOLTAGE;
}

// ==========================================================
// SENSOR RESISTANCE
// ==========================================================

float SensorManager::calculateResistance(
    float voltage
)
{
    if (voltage <= 0.01)
    {
        return 9999.0;
    }

    return (
        (ADC_REFERENCE_VOLTAGE - voltage)
        / voltage
    ) * MQ135_RL;
}

// ==========================================================
// R0 CALIBRATION
// ==========================================================

float SensorManager::calibrateR0(
    float sensorResistance
)
{
    return (
        sensorResistance /
        MQ135_CLEAN_AIR_RATIO
    );
}

// ==========================================================
// GAS PPM ESTIMATION
// ==========================================================

float SensorManager::calculatePPM(
    float sensorResistance
)
{
    /*
    ==========================================================
    MQ135 Approximation Model

    PPM = A * (Rs/R0)^B

    These coefficients are demonstration values
    suitable for portfolio projects and simulation.

    Replace with experimentally calibrated values
    for production deployments.
    ==========================================================
    */

    const float A = 116.6020682;
    const float B = -2.769034857;

    float ratio =
        sensorResistance / r0;

    float ppm =
        A * pow(ratio, B);

    if (ppm < 0)
    {
        ppm = 0;
    }

    return ppm;
}

// ==========================================================
// VALIDATION
// ==========================================================

bool SensorManager::isValidReading(
    float value
)
{
    return !isnan(value);
}

// ==========================================================
// READ ALL SENSORS
// ==========================================================

SensorData SensorManager::readAllSensors()
{
    SensorData data;

    data.temperature =
        readTemperature();

    data.humidity =
        readHumidity();

    data.rawADC =
        readMQ135ADC();

    data.voltage =
        calculateVoltage(
            data.rawADC
        );

    data.resistance =
        calculateResistance(
            data.voltage
        );

    data.gasPPM =
        calculatePPM(
            data.resistance
        );

    data.valid =
        isValidReading(
            data.temperature
        ) &&
        isValidReading(
            data.humidity
        );

#if ENABLE_SERIAL_DEBUG

    Serial.println(
        "-----------------------------"
    );

    Serial.print("Temperature : ");
    Serial.print(data.temperature);
    Serial.println(" C");

    Serial.print("Humidity    : ");
    Serial.print(data.humidity);
    Serial.println(" %");

    Serial.print("ADC         : ");
    Serial.println(data.rawADC);

    Serial.print("Voltage     : ");
    Serial.println(data.voltage);

    Serial.print("Resistance  : ");
    Serial.println(data.resistance);

    Serial.print("Gas PPM     : ");
    Serial.println(data.gasPPM);

#endif

    return data;
}

// ==========================================================
// GETTERS / SETTERS
// ==========================================================

float SensorManager::getR0() const
{
    return r0;
}

void SensorManager::setR0(
    float newR0
)
{
    r0 = newR0;
}

/*
==============================================================
Future Improvements
==============================================================

1. Moving Average Filtering
2. Kalman Filtering
3. Multiple Sample Averaging
4. Dynamic R0 Calibration
5. Temperature Compensation
6. Humidity Compensation
7. Sensor Fault Detection
8. Auto-Recovery Logic

==============================================================
*/