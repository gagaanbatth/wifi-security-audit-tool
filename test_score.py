import pytest
from analyzer.score import calculate_risk


@pytest.mark.parametrize(
    "security, expected_score, expected_level",
    [
        ("OPEN", 70, "HIGH"),
        ("WEP", 80, "HIGH"),
        ("WPA", 50, "MEDIUM"),
        ("WPA2", 15, "LOW"),
        ("WPA3", 5, "LOW"),
        ("WPA2/WPA3", 15, "LOW"),
        ("Unknown", 40, "MEDIUM"),
    ],
)
def test_risk_scores(security, expected_score, expected_level):
    result = calculate_risk({"security": security})

    assert result["risk_score"] == expected_score
    assert result["risk_level"] == expected_level
    assert isinstance(result["reasons"], list)
    assert len(result["reasons"]) > 0


def test_missing_security_is_handled():
    result = calculate_risk({})

    assert result["risk_score"] == 40
    assert result["risk_level"] == "MEDIUM"


def test_none_security_is_handled():
    result = calculate_risk({"security": None})

    assert result["risk_score"] == 40
    assert result["risk_level"] == "MEDIUM"


def test_score_stays_within_valid_range():
    result = calculate_risk({"security": "WEP"})

    assert 0 <= result["risk_score"] <= 100
