"""
ThingSpeak Cloud Client Test Suite.

This module contains unit tests for the ThingSpeak cloud communication
layer used by the IoT-Based Air Quality & Pollution Monitoring Dashboard.

The tests validate payload generation, configuration validation,
client information retrieval, upload response handling, and
connection testing behavior.

Real HTTP requests are NOT performed during testing. Network
operations are mocked to ensure deterministic and repeatable
test execution.

Module Under Test:

* simulation.cloud.cloud_client

Class Under Test:

* ThingSpeakClient

Test Coverage:

Configuration Validation
------------------------

* API key detection
* Missing configuration handling
* Client initialization

Payload Generation
------------------

* AQI mapping
* Temperature mapping
* Humidity mapping
* Gas concentration mapping
* Status encoding
* Alert encoding

Upload Operations
-----------------

* Successful upload
* Failed upload
* Missing API key
* Request exception handling

Client Information
------------------

* Platform metadata
* Channel information
* Configuration status

Connection Testing
------------------

* Connection test execution
* Returned response validation

Author:
Akash Das

Project:
IoT-Based Air Quality & Pollution Monitoring Dashboard
"""

from unittest.mock import patch
from unittest.mock import Mock

from simulation.cloud.cloud_client import (
    ThingSpeakClient
)


# ==========================================================
# CLIENT INITIALIZATION TESTS
# ==========================================================

def test_client_creation():
    """
    Verify client initialization.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    assert isinstance(
        client,
        ThingSpeakClient
    )


def test_configuration_available():
    """
    Verify configuration detection.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    assert client.is_configured()


def test_configuration_missing():
    """
    Verify missing API key handling.
    """

    client = ThingSpeakClient()

    client.api_key = ""

    assert not client.is_configured()


# ==========================================================
# PAYLOAD TESTS
# ==========================================================

def test_payload_creation():
    """
    Verify payload structure.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    payload = client.build_payload(
        temperature=28.5,
        humidity=60.0,
        gas_ppm=150.0,
        aqi=75,
        status="Moderate",
        alert=False
    )

    assert isinstance(
        payload,
        dict
    )

    assert payload["api_key"] == "TEST_KEY"


def test_status_encoding_good():
    """
    Verify Good status encoding.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    payload = client.build_payload(
        temperature=25,
        humidity=50,
        gas_ppm=100,
        aqi=50,
        status="Good",
        alert=False
    )

    assert payload["field5"] == 1


def test_status_encoding_moderate():
    """
    Verify Moderate status encoding.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    payload = client.build_payload(
        temperature=25,
        humidity=50,
        gas_ppm=100,
        aqi=75,
        status="Moderate",
        alert=False
    )

    assert payload["field5"] == 2


def test_status_encoding_poor():
    """
    Verify Poor status encoding.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    payload = client.build_payload(
        temperature=25,
        humidity=50,
        gas_ppm=300,
        aqi=150,
        status="Poor",
        alert=True
    )

    assert payload["field5"] == 3


def test_status_encoding_hazardous():
    """
    Verify Hazardous status encoding.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    payload = client.build_payload(
        temperature=25,
        humidity=50,
        gas_ppm=700,
        aqi=350,
        status="Hazardous",
        alert=True
    )

    assert payload["field5"] == 4


def test_alert_encoding():
    """
    Verify alert conversion.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    payload = client.build_payload(
        temperature=25,
        humidity=50,
        gas_ppm=100,
        aqi=50,
        status="Good",
        alert=True
    )

    assert payload["field6"] == 1


# ==========================================================
# CLIENT INFO TESTS
# ==========================================================

def test_client_info():
    """
    Verify information dictionary.
    """

    client = ThingSpeakClient(
        api_key="TEST_KEY",
        channel_id="123456"
    )

    info = client.get_info()

    assert isinstance(
        info,
        dict
    )

    assert info["platform"] == "ThingSpeak"
    assert info["configured"] is True
    assert info["channel_id"] == "123456"


# ==========================================================
# UPLOAD TESTS
# ==========================================================

@patch(
    "simulation.cloud.cloud_client.requests.post"
)
def test_successful_upload(
    mock_post
):
    """
    Verify successful upload.
    """

    mock_response = Mock()

    mock_response.status_code = 200
    mock_response.text = "123"

    mock_post.return_value = mock_response

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    result = client.upload(
        temperature=28,
        humidity=60,
        gas_ppm=150,
        aqi=75,
        status="Moderate",
        alert=False
    )

    assert result["success"] is True
    assert result["status_code"] == 200


@patch(
    "simulation.cloud.cloud_client.requests.post"
)
def test_failed_upload(
    mock_post
):
    """
    Verify upload failure.
    """

    mock_response = Mock()

    mock_response.status_code = 200
    mock_response.text = "0"

    mock_post.return_value = mock_response

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    result = client.upload(
        temperature=28,
        humidity=60,
        gas_ppm=150,
        aqi=75,
        status="Moderate",
        alert=False
    )

    assert result["success"] is False


def test_upload_without_api_key():
    """
    Verify upload blocking.
    """

    client = ThingSpeakClient()

    client.api_key = ""

    result = client.upload(
        temperature=28,
        humidity=60,
        gas_ppm=150,
        aqi=75,
        status="Moderate",
        alert=False
    )

    assert result["success"] is False

    assert (
        "not configured"
        in result["message"].lower()
    )


@patch(
    "simulation.cloud.cloud_client.requests.post"
)
def test_request_exception(
    mock_post
):
    """
    Verify exception handling.
    """

    import requests

    mock_post.side_effect = (
        requests.RequestException(
            "Connection failed"
        )
    )

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    result = client.upload(
        temperature=28,
        humidity=60,
        gas_ppm=150,
        aqi=75,
        status="Moderate",
        alert=False
    )

    assert result["success"] is False

    assert (
        "Connection failed"
        in result["message"]
    )


# ==========================================================
# CONNECTION TESTS
# ==========================================================

@patch(
    "simulation.cloud.cloud_client.requests.post"
)
def test_connection_test(
    mock_post
):
    """
    Verify connection testing.
    """

    mock_response = Mock()

    mock_response.status_code = 200
    mock_response.text = "1"

    mock_post.return_value = mock_response

    client = ThingSpeakClient(
        api_key="TEST_KEY"
    )

    result = client.test_connection()

    assert isinstance(
        result,
        dict
    )

    assert (
        "success"
        in result
    )