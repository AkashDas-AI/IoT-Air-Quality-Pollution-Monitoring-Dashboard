/*
==============================================================
ESP32 Air Quality Monitor Configuration
==============================================================

This file centralizes all configurable parameters used by the
ESP32 firmware.

Responsibilities:

* GPIO Pin Definitions
* WiFi Credentials
* ThingSpeak Configuration
* Sensor Calibration Constants
* AQI Thresholds
* Sampling Intervals
* Alert Configuration

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#ifndef CONFIG_H
#define CONFIG_H

// ==========================================================
// WIFI CONFIGURATION
// ==========================================================

const char* WIFI_SSID = "YOUR_WIFI_NAME";
const char* WIFI_PASSWORD = "YOUR_WIFI_PASSWORD";

// ==========================================================
// THINGSPEAK CONFIGURATION
// ==========================================================

const char* THINGSPEAK_API_KEY = "YOUR_THINGSPEAK_WRITE_API_KEY";

const char* THINGSPEAK_SERVER =
    "http://api.thingspeak.com/update";

// ==========================================================
// GPIO PIN MAPPING
// ==========================================================

// MQ135 Analog Output
#define MQ135_ANALOG_PIN 34

// DHT Sensor
#define DHT_PIN 4

// Status LEDs
#define GREEN_LED_PIN 18
#define YELLOW_LED_PIN 19
#define RED_LED_PIN 21

// Buzzer
#define BUZZER_PIN 22

// ==========================================================
// DHT CONFIGURATION
// ==========================================================

// Uncomment one

#define DHT22_SENSOR
// #define DHT11_SENSOR

#ifdef DHT22_SENSOR
#define DHT_TYPE DHT22
#endif

#ifdef DHT11_SENSOR
#define DHT_TYPE DHT11
#endif

// ==========================================================
// MQ135 CONFIGURATION
// ==========================================================

// ADC Resolution
const int ADC_RESOLUTION = 4095;

// ESP32 ADC Reference Voltage
const float ADC_REFERENCE_VOLTAGE = 3.3;

// Load Resistance (kΩ)
const float MQ135_RL = 10.0;

// Clean Air Calibration Factor
const float MQ135_CLEAN_AIR_RATIO = 3.6;

// Initial R0 Estimate
const float DEFAULT_R0 = 10.0;

// ==========================================================
// AIR QUALITY THRESHOLDS
// ==========================================================

// Simulated PPM Ranges

const float GOOD_PPM_MAX = 100.0;

const float MODERATE_PPM_MAX = 200.0;

const float POOR_PPM_MAX = 400.0;

const float HAZARDOUS_PPM_MIN = 400.0;

// ==========================================================
// AQI CLASSIFICATION
// ==========================================================

enum AirQualityStatus
{
    GOOD = 1,
    MODERATE = 2,
    POOR = 3,
    HAZARDOUS = 4
};

// ==========================================================
// TIMING CONFIGURATION
// ==========================================================

// Sensor Polling Interval
const unsigned long SENSOR_INTERVAL_MS =
    5000;

// Cloud Upload Interval
const unsigned long CLOUD_INTERVAL_MS =
    15000;

// Alert Evaluation Interval
const unsigned long ALERT_INTERVAL_MS =
    1000;

// ==========================================================
// BUZZER SETTINGS
// ==========================================================

const int BUZZER_FREQUENCY = 2000;

const int BUZZER_CHANNEL = 0;

const int BUZZER_RESOLUTION = 8;

// ==========================================================
// LED BRIGHTNESS
// ==========================================================

const int LED_ON = HIGH;

const int LED_OFF = LOW;

// ==========================================================
// DEBUGGING
// ==========================================================

#define SERIAL_BAUD_RATE 115200

#define ENABLE_SERIAL_DEBUG true

// ==========================================================
// STATUS LABELS
// ==========================================================

const char* STATUS_TEXT[] =
{
    "UNKNOWN",
    "GOOD",
    "MODERATE",
    "POOR",
    "HAZARDOUS"
};

#endif

/*
==============================================================
Expected Hardware Wiring
==============================================================

MQ135
------
VCC -> 5V
GND -> GND
AO  -> GPIO34

DHT22
------
VCC -> 3.3V
GND -> GND
DATA -> GPIO4

GREEN LED
---------
GPIO18 -> 220Ω -> LED -> GND

YELLOW LED
----------
GPIO19 -> 220Ω -> LED -> GND

RED LED
-------
GPIO21 -> 220Ω -> LED -> GND

BUZZER
------
GPIO22 -> Buzzer -> GND

==============================================================
*/