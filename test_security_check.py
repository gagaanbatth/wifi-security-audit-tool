import pytest
from analyzer.security_check import analyze_network


@pytest.mark.parametrize(
    "security, expected_issue",
    [
        ("OPEN", "No Wi-Fi encryption detected"),
        ("WEP", "WEP encryption is obsolete and insecure"),
        ("WPA", "Older WPA security detected"),
        ("WPA2", None),
        ("WPA3", None),
        ("WPA2/WPA3", "WPA2/WPA3 mixed security mode detected"),
        ("Unknown", "Security type could not be verified"),
    ],
)
def test_security_analysis(security, expected_issue):
    result = analyze_network({"ssid": "TestNetwork", "security": security})

    assert result["ssid"] == "TestNetwork"
    assert result["security"] == security.upper()
    assert isinstance(result["issues"], list)
    assert isinstance(result["recommendations"], list)
    assert result["recommendations"]

    if expected_issue is None:
        assert result["issues"] == []
    else:
        assert expected_issue in result["issues"]


def test_missing_security_does_not_crash():
    result = analyze_network({})

    assert result["security"] == "UNKNOWN"
    assert result["issues"]


def test_none_security_does_not_crash():
    result = analyze_network({"security": None})

    assert result["security"] == "UNKNOWN"
    assert result["issues"]


def test_network_details_are_preserved():
    result = analyze_network({
        "ssid": "College_WiFi",
        "security": "WPA2",
        "signal": 75,
        "channel": 6,
    })

    assert result["ssid"] == "College_WiFi"
    assert result["signal"] == 75
    assert result["channel"] == 6
