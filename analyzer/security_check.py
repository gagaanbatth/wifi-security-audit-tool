
def analyze_network(network):
    """
    Analyze reported Wi-Fi security information.

    This is a basic rule-based check. It cannot verify the
    router's complete configuration from the security label alone.
    """
    raw_security = network.get("security", "Unknown")

    if raw_security is None:
        security = "UNKNOWN"
    else:
        security = str(raw_security).strip().upper()

    issues = []
    recommendations = []

    if security in ("OPEN", "--", ""):
        issues.append("No Wi-Fi encryption detected")
        recommendations.append("Enable WPA2-AES or WPA3")

    elif security == "UNKNOWN" or security == "N/A":
        issues.append("Security type could not be verified")
        recommendations.append(
            "Check the encryption settings in the router"
        )

    elif "WEP" in security:
        issues.append("WEP encryption is obsolete and insecure")
        recommendations.append("Replace WEP with WPA2-AES or WPA3")

    elif "WPA2" in security and "WPA3" in security:
        issues.append("WPA2/WPA3 mixed security mode detected")
        recommendations.append(
            "Prefer WPA3 where all required devices support it"
        )
        recommendations.append(
            "Verify router configuration and connected-device compatibility"
        )

    elif "WPA3" in security:
        recommendations.append(
            "Verify router firmware and security configuration are up to date"
        )
        recommendations.append(
            "Use a strong, unique Wi-Fi password"
        )

    elif "WPA2" in security:
        recommendations.append(
            "Use WPA2-AES rather than outdated encryption options"
        )
        recommendations.append("Use a strong, unique Wi-Fi password")
        recommendations.append("Disable WPS if it is enabled")

    elif "WPA" in security:
        issues.append("Older WPA security detected")
        recommendations.append("Upgrade to WPA2-AES or WPA3")

    else:
        issues.append("Security type could not be verified")
        recommendations.append(
            "Check the encryption settings in the router"
        )

    return {
        "ssid": network.get("ssid", "[Hidden]"),
        "security": security,
        "signal": network.get("signal", 0),
        "channel": network.get("channel", "Unknown"),
        "issues": issues,
        "recommendations": recommendations,
    }

