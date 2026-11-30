
from unittest.mock import Mock, patch

import requests

from main import (
    validate_ip,
    get_ip_version,
    get_ipv4,
    get_ipv6,
    get_ip_information
)


# IP VALIDATION TESTS

def test_valid_ipv4():
    assert validate_ip("8.8.8.8") is True


def test_valid_ipv6():
    assert validate_ip("2001:4860:4860::8888") is True


def test_invalid_ip():
    assert validate_ip("999.999.999.999") is False


def test_empty_ip():
    assert validate_ip("") is False


def test_none_ip():
    assert validate_ip(None) is False


# IP VERSION TESTS

def test_ipv4_version():
    assert get_ip_version("192.168.1.1") == "IPv4"


def test_ipv6_version():
    assert get_ip_version("2001:db8::1") == "IPv6"


def test_invalid_ip_version():
    assert get_ip_version("invalid-ip") == "Invalid"


# IPV4 API TESTS

@patch("main.requests.get")
def test_get_ipv4_success(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"ip": "8.8.8.8"}
    mock_get.return_value = mock_response

    result = get_ipv4()

    assert result == "8.8.8.8"


@patch("main.requests.get")
def test_get_ipv4_failure(mock_get):
    mock_get.side_effect = requests.RequestException(
        "Connection failed"
    )

    assert get_ipv4() == "Unavailable"


@patch("main.requests.get")
def test_get_ipv4_invalid_address(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "ip": "2001:db8::1"
    }
    mock_get.return_value = mock_response

    assert get_ipv4() == "Unavailable"


# IPV6 API TESTS

@patch("main.requests.get")
def test_get_ipv6_success(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {
        "ip": "2001:4860:4860::8888"
    }
    mock_get.return_value = mock_response

    assert get_ipv6() == "2001:4860:4860::8888"


@patch("main.requests.get")
def test_get_ipv6_failure(mock_get):
    mock_get.side_effect = requests.RequestException(
        "Connection failed"
    )

    assert get_ipv6() == "Unavailable"


# IP INFORMATION TESTS

@patch("main.requests.get")
def test_get_ip_information_success(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = {
        "success": True,
        "ip": "8.8.8.8",
        "country": "United States",
        "country_code": "US",
        "city": "Mountain View",
        "region": "California",
        "connection": {
            "isp": "Google LLC",
            "asn": 15169
        }
    }

    mock_get.return_value = mock_response

    result = get_ip_information("8.8.8.8")

    assert result["ip"] == "8.8.8.8"
    assert result["country_name"] == "United States"
    assert result["country"] == "US"
    assert result["city"] == "Mountain View"
    assert result["region"] == "California"
    assert result["org"] == "Google LLC"
    assert result["asn"] == 15169


@patch("main.requests.get")
def test_get_ip_information_invalid_address(mock_get):
    result = get_ip_information("invalid-ip")

    assert result is None
    mock_get.assert_not_called()


@patch("main.requests.get")
def test_get_ip_information_api_failure(mock_get):
    mock_response = Mock()
    mock_response.json.return_value = {"success": False}
    mock_get.return_value = mock_response

    assert get_ip_information("8.8.8.8") is None


@patch("main.requests.get")
def test_get_ip_information_connection_failure(mock_get):
    mock_get.side_effect = requests.RequestException(
        "Connection failed"
    )

    assert get_ip_information("8.8.8.8") is None
