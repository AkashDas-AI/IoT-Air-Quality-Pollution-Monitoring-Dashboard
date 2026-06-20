"""
ThingSpeak Cloud Communication Client.

This module provides the networking layer responsible for transmitting
environmental telemetry from the simulation engine to cloud dashboards.

The initial implementation targets ThingSpeak using HTTP POST requests,
but the architecture is intentionally designed so additional platforms
(MQTT, AWS IoT, Node-RED, Azure IoT, etc.) can be integrated later.

Responsibilities:

* Build cloud payloads
* Upload telemetry to ThingSpeak
* Validate configuration
* Handle connection failures
* Parse HTTP responses
* Provide upload status information

Author: Akash Das
Project: IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from __future__ import annotations

from typing import Any

import requests

from simulation.config.settings import (
    THINGSPEAK_API_KEY,
    THINGSPEAK_CHANNEL_ID,
    THINGSPEAK_BASE_URL
)

from simulation.config.constants import (
    THINGSPEAK_FIELD_AQI,
    THINGSPEAK_FIELD_TEMPERATURE,
    THINGSPEAK_FIELD_HUMIDITY,
    THINGSPEAK_FIELD_GAS,
    THINGSPEAK_FIELD_STATUS,
    THINGSPEAK_FIELD_ALERT
)


# ==========================================================
# THINGSPEAK CLIENT
# ==========================================================

class ThingSpeakClient:
    """
    ThingSpeak telemetry upload client.

    Example
    -------
    client = ThingSpeakClient()

    client.upload(
        temperature=28.5,
        humidity=61.2,
        gas_ppm=185.7,
        aqi=92,
        status="Moderate",
        alert=False
    )
    """

    def __init__(
        self,
        api_key: str | None = None,
        channel_id: str | None = None,
        base_url: str | None = None
    ) -> None:

        self.api_key = api_key or THINGSPEAK_API_KEY
        self.channel_id = channel_id or THINGSPEAK_CHANNEL_ID
        self.base_url = base_url or THINGSPEAK_BASE_URL

    # ======================================================
    # CONFIGURATION CHECK
    # ======================================================

    def is_configured(
        self
    ) -> bool:
        """
        Check whether ThingSpeak credentials exist.

        Returns
        -------
        bool
        """

        return bool(self.api_key)

    # ======================================================
    # PAYLOAD CREATION
    # ======================================================

    def build_payload(
        self,
        temperature: float,
        humidity: float,
        gas_ppm: float,
        aqi: int,
        status: str,
        alert: bool
    ) -> dict[str, Any]:
        """
        Create ThingSpeak-compatible payload.

        Returns
        -------
        dict
        """

        status_map = {
            "Good": 1,
            "Moderate": 2,
            "Poor": 3,
            "Hazardous": 4
        }

        return {
            "api_key": self.api_key,

            THINGSPEAK_FIELD_AQI: aqi,
            THINGSPEAK_FIELD_TEMPERATURE: temperature,
            THINGSPEAK_FIELD_HUMIDITY: humidity,
            THINGSPEAK_FIELD_GAS: gas_ppm,
            THINGSPEAK_FIELD_STATUS: status_map.get(status, 0),
            THINGSPEAK_FIELD_ALERT: int(alert)
        }

    # ======================================================
    # DATA UPLOAD
    # ======================================================

    def upload(
        self,
        temperature: float,
        humidity: float,
        gas_ppm: float,
        aqi: int,
        status: str,
        alert: bool,
        timeout: int = 10
    ) -> dict[str, Any]:
        """
        Upload telemetry to ThingSpeak.

        Returns
        -------
        dict
            Upload result.
        """

        if not self.is_configured():

            return {
                "success": False,
                "status_code": None,
                "message": (
                    "ThingSpeak API key "
                    "is not configured."
                )
            }

        payload = self.build_payload(
            temperature=temperature,
            humidity=humidity,
            gas_ppm=gas_ppm,
            aqi=aqi,
            status=status,
            alert=alert
        )

        try:

            response = requests.post(
                self.base_url,
                data=payload,
                timeout=timeout
            )

            success = (
                response.status_code == 200
                and response.text.strip() != "0"
            )

            return {
                "success": success,
                "status_code": response.status_code,
                "response": response.text.strip(),
                "message": (
                    "Upload successful."
                    if success
                    else "Upload failed."
                )
            }

        except requests.RequestException as error:

            return {
                "success": False,
                "status_code": None,
                "message": str(error)
            }

    # ======================================================
    # CONNECTION TEST
    # ======================================================

    def test_connection(
        self
    ) -> dict[str, Any]:
        """
        Verify whether cloud communication is possible.

        Returns
        -------
        dict
        """

        return self.upload(
            temperature=25.0,
            humidity=50.0,
            gas_ppm=100.0,
            aqi=50,
            status="Good",
            alert=False
        )

    # ======================================================
    # CLIENT INFORMATION
    # ======================================================

    def get_info(
        self
    ) -> dict[str, Any]:
        """
        Return client configuration summary.

        Returns
        -------
        dict
        """

        return {
            "platform": "ThingSpeak",
            "configured": self.is_configured(),
            "channel_id": self.channel_id,
            "base_url": self.base_url
        }


# ==========================================================
# TEST EXECUTION
# ==========================================================

if __name__ == "__main__":

    client = ThingSpeakClient()

    print("\nThingSpeak Client Information")
    print("-" * 50)

    for key, value in client.get_info().items():
        print(f"{key:<15}: {value}")

    print("-" * 50)

    if client.is_configured():

        result = client.test_connection()

        print("\nConnection Test Result")
        print("-" * 50)

        for key, value in result.items():
            print(f"{key:<15}: {value}")

    else:

        print(
            "\nThingSpeak credentials not configured."
            "\nUpdate your .env file first."
        )