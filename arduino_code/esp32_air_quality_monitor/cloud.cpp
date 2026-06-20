/*
==============================================================
ThingSpeak Cloud Communication Implementation
==============================================================

This module handles:

* WiFi connectivity
* Automatic reconnection
* ThingSpeak payload generation
* HTTP data transmission
* Cloud response parsing

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
==============================================================
*/

#include "cloud.h"

// ==========================================================
// GLOBAL INSTANCE
// ==========================================================

CloudClient Cloud;

// ==========================================================
// CONSTRUCTOR
// ==========================================================

CloudClient::CloudClient()
{
    connected = false;
}

// ==========================================================
// INITIALIZATION
// ==========================================================

void CloudClient::begin()
{
#if ENABLE_SERIAL_DEBUG

    Serial.println();
    Serial.println(
        "[Cloud] Initializing WiFi..."
    );

#endif

    connectWiFi();
}

// ==========================================================
// WIFI CONNECTION
// ==========================================================

bool CloudClient::connectWiFi()
{
    WiFi.mode(WIFI_STA);

    WiFi.begin(
        WIFI_SSID,
        WIFI_PASSWORD
    );

#if ENABLE_SERIAL_DEBUG

    Serial.print(
        "[Cloud] Connecting"
    );

#endif

    int retries = 0;

    while (
        WiFi.status() != WL_CONNECTED &&
        retries < 20
    )
    {
        delay(500);

#if ENABLE_SERIAL_DEBUG

        Serial.print(".");

#endif

        retries++;
    }

    connected =
        (WiFi.status() == WL_CONNECTED);

#if ENABLE_SERIAL_DEBUG

    Serial.println();

    if (connected)
    {
        Serial.println(
            "[Cloud] WiFi Connected"
        );

        Serial.print(
            "[Cloud] IP Address: "
        );

        Serial.println(
            WiFi.localIP()
        );
    }
    else
    {
        Serial.println(
            "[Cloud] Connection Failed"
        );
    }

#endif

    return connected;
}

// ==========================================================
// WIFI STATUS
// ==========================================================

bool CloudClient::isWiFiConnected()
{
    return (
        WiFi.status() ==
        WL_CONNECTED
    );
}

// ==========================================================
// WIFI RECONNECT
// ==========================================================

void CloudClient::reconnectWiFi()
{
    if (!isWiFiConnected())
    {
#if ENABLE_SERIAL_DEBUG

        Serial.println(
            "[Cloud] Reconnecting WiFi..."
        );

#endif

        WiFi.disconnect();

        delay(1000);

        connectWiFi();
    }
}

// ==========================================================
// GET IP ADDRESS
// ==========================================================

String CloudClient::getIPAddress()
{
    if (!isWiFiConnected())
    {
        return "Not Connected";
    }

    return WiFi.localIP().toString();
}

// ==========================================================
// URL BUILDER
// ==========================================================

String CloudClient::buildURL(
    const SensorData& sensorData,
    const AQIData& aqiData
)
{
    String url =
        String(THINGSPEAK_SERVER);

    url += "?api_key=";
    url += THINGSPEAK_API_KEY;

    url += "&field1=";
    url += String(aqiData.aqi);

    url += "&field2=";
    url += String(
        sensorData.temperature,
        2
    );

    url += "&field3=";
    url += String(
        sensorData.humidity,
        2
    );

    url += "&field4=";
    url += String(
        sensorData.gasPPM,
        2
    );

    url += "&field5=";
    url += String(
        (int)aqiData.status
    );

    url += "&field6=";
    url += String(
        (int)aqiData.alert
    );

    return url;
}

// ==========================================================
// DATA UPLOAD
// ==========================================================

CloudResponse CloudClient::upload(
    const SensorData& sensorData,
    const AQIData& aqiData
)
{
    CloudResponse result;

    result.success = false;
    result.httpCode = 0;
    result.response = "";
    result.message = "";

    reconnectWiFi();

    if (!isWiFiConnected())
    {
        result.message =
            "WiFi Not Connected";

        return result;
    }

    HTTPClient http;

    String url =
        buildURL(
            sensorData,
            aqiData
        );

#if ENABLE_SERIAL_DEBUG

    Serial.println();
    Serial.println(
        "[Cloud] Uploading Data..."
    );

    Serial.println(url);

#endif

    http.begin(url);

    int httpCode =
        http.GET();

    result.httpCode =
        httpCode;

    if (httpCode > 0)
    {
        result.response =
            http.getString();

        result.success =
            (result.response != "0");

        result.message =
            result.success
                ? "Upload Successful"
                : "Upload Failed";
    }
    else
    {
        result.message =
            "HTTP Request Failed";
    }

#if ENABLE_SERIAL_DEBUG

    Serial.print(
        "[Cloud] HTTP Code: "
    );

    Serial.println(
        result.httpCode
    );

    Serial.print(
        "[Cloud] Response: "
    );

    Serial.println(
        result.response
    );

#endif

    http.end();

    return result;
}

// ==========================================================
// CONNECTION INFO
// ==========================================================

void CloudClient::printConnectionInfo()
{
    Serial.println();
    Serial.println(
        "================================"
    );

    Serial.println(
        "ThingSpeak Cloud Information"
    );

    Serial.println(
        "================================"
    );

    Serial.print(
        "WiFi Status : "
    );

    Serial.println(
        isWiFiConnected()
            ? "Connected"
            : "Disconnected"
    );

    Serial.print(
        "IP Address  : "
    );

    Serial.println(
        getIPAddress()
    );

    Serial.print(
        "Server      : "
    );

    Serial.println(
        THINGSPEAK_SERVER
    );

    Serial.println(
        "================================"
    );
}

/*
==============================================================
ThingSpeak Upload Example
==============================================================

http://api.thingspeak.com/update
?api_key=XXXXXXXXXXXXXXX
&field1=75
&field2=29.50
&field3=61.20
&field4=180.75
&field5=2
&field6=0

==============================================================
Field Mapping
==============================================================

field1 = AQI

field2 = Temperature

field3 = Humidity

field4 = Gas PPM

field5 = Pollution Status

    1 = Good
    2 = Moderate
    3 = Poor
    4 = Hazardous

field6 = Alert

    0 = Safe
    1 = Alert

==============================================================
*/