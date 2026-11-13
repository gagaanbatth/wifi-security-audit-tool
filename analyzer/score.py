
def calculate_risk(network):
    """
    Estimate Wi-Fi risk using the reported security type.

    This is a preliminary rule-based score, not a complete
    wireless security assessment.
    """
    raw_security = network.get("security", "Unknown")

    if raw_security is None:
        security = "UNKNOWN"
    else:
        security = str(raw_security).strip().upper()

    reasons = []

    # Handle missing or unrecognized security information.
    if security in ("", "UNKNOWN", "N/A", "NONE"):
        risk = 40
        reasons.append(
            "Security type is unknown or unverified"
        )

    # Open networks have no detected Wi-Fi encryption.
    elif security in ("OPEN", "--"):
        risk = 70
        reasons.append(
            "Network has no detected Wi-Fi encryption"
        )

    # Check legacy or weak security before WPA2/WPA3.
    elif "WEP" in security:
        risk = 80
        reasons.append(
            "WEP is obsolete and insecure"
        )

    elif "WPA3" in security and "WPA2" in security:
        risk = 15
        reasons.append(
            "WPA2/WPA3 mixed mode detected; verify "
            "configuration and connected-device security"
        )

    elif "WPA3" in security:
        risk = 5
        reasons.append(
            "WPA3 detected; verify configuration and "
            "password security"
        )

    elif "WPA2" in security:
        risk = 15
        reasons.append(
            "WPA2 detected; verify password strength "
            "and router configuration"
        )

    elif "WPA" in security:
        risk = 50
        reasons.append(
            "Legacy WPA security detected"
        )

    else:
        risk = 40
        reasons.append(
            "Security type is unknown or unverified"
        )

    risk = max(0, min(int(risk), 100))

    if risk >= 60:
        level = "HIGH"
    elif risk >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk_score": risk,
        "risk_level": level,
        "reasons": reasons
    }

