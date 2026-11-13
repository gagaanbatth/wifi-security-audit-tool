
import json
from analyzer.score import calculate_risk

with open("data/sample_networks.json", encoding="utf-8") as file:
    networks = json.load(file)

print("\n===== WI-FI RISK ASSESSMENT =====\n")

for network in networks:
    result = calculate_risk(network)

    print(f"Network    : {network['ssid']}")
    print(f"Encryption : {network['security']}")
    print(f"Risk Score : {result['risk_score']}/100")
    print(f"Risk Level : {result['risk_level']}")

    for reason in result["reasons"]:
        print(f"  - {reason}")

    print("-" * 40)
