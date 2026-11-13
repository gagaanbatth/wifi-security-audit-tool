
import json

from database.database import (
    initialize_database,
    save_result,
    get_history,
)
from analyzer.security_check import analyze_network
from analyzer.score import calculate_risk

with open("data/sample_networks.json", encoding="utf-8") as file:
    networks = json.load(file)

initialize_database()

for network in networks:
    analysis = analyze_network(network)
    risk = calculate_risk(network)

    save_result(network, analysis, risk)

print("\n===== SAVED AUDIT HISTORY =====\n")

for row in get_history():
    audit_id, ssid, security, score, level, timestamp = row

    print(f"ID: {audit_id} | Network: {ssid}")
    print(f"Security: {security} | Risk: {score}/100 ({level})")
    print(f"Audited at: {timestamp}")
    print("-" * 50)
