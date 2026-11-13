
import json
from analyzer.security_check import analyze_network

with open("data/sample_networks.json", encoding="utf-8") as file:
    networks = json.load(file)

print("\n===== WI-FI SECURITY AUDIT RESULTS =====\n")

for network in networks:
    result = analyze_network(network)

    print(f"Network: {result['ssid']}")
    print(f"Security: {result['security']}")
    print(f"Signal: {result['signal']}%")
    print(f"Channel: {result['channel']}")

    if result["issues"]:
        print("Issues:")
        for issue in result["issues"]:
            print(f"  - {issue}")
    else:
        print("No obvious encryption issue detected.")

    if result["recommendations"]:
        print("Recommendations:")
        for recommendation in result["recommendations"]:
            print(f"  - {recommendation}")

    print("-" * 45)
