
import requests
import ipaddress

# api config

IPV4_URL = "https://api.ipify.org?format=json"
IPV6_URL = "https://api6.ipify.org?format=json"

TIMEOUT = 5


# IP validation

def validate_ip(ip_address):
    """Checks whether an IP address is valid."""

    if not ip_address:
        return False

    try:
        ipaddress.ip_address(ip_address)
        return True

    except ValueError:
        return False


def get_ip_version(ip_address):
    """Identifies whether an address is IPv4 or IPv6."""

    try:
        address = ipaddress.ip_address(ip_address)
        return f"IPv{address.version}"

    except ValueError:
        return "Invalid"


# api functions

def get_ipv4():
    """Gets IPv4 address using ipify."""

    try:
        response = requests.get(IPV4_URL, timeout=TIMEOUT)
        response.raise_for_status()

        data = response.json()
        ip = data["ip"]

        if get_ip_version(ip) != "IPv4":
            return "Unavailable"

        return ip

    except (
        requests.RequestException,
        KeyError,
        ValueError,
        TypeError
    ):
        return "Unavailable"


def get_ipv6():
    """Gets IPv6 address using ipify."""

    try:
        response = requests.get(IPV6_URL, timeout=TIMEOUT)
        response.raise_for_status()

        data = response.json()
        ip = data["ip"]

        if get_ip_version(ip) != "IPv6":
            return "Unavailable"

        return ip

    except (
        requests.RequestException,
        KeyError,
        ValueError,
        TypeError
    ):
        return "Unavailable"


def get_ip_information(ip_address):
    """Gets extra IP information using ipwho.is."""

    if not validate_ip(ip_address):
        return None

    try:
        response = requests.get(
            f"https://ipwho.is/{ip_address}",
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if not data.get("success"):
            return None

        connection = data.get("connection", {})

        return {
            "ip": data.get("ip", "Unavailable"),
            "country_name": data.get("country", "Unavailable"),
            "country": data.get("country_code", "Unavailable"),
            "city": data.get("city", "Unavailable"),
            "region": data.get("region", "Unavailable"),
            "org": connection.get("isp", "Unavailable"),
            "asn": connection.get("asn", "Unavailable")
        }

    except (
        requests.RequestException,
        ValueError,
        TypeError
    ):
        return None


# launch

if __name__ == "__main__":
    from gui import create_application

    create_application()
