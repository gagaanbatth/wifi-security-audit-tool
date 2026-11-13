

import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

from utils.banner import show_banner
from scanner.wifi_scan import scan_wifi
from analyzer.security_check import analyze_network
from analyzer.score import calculate_risk
from database.database import (
    initialize_database,
    save_result,
    get_history,
)
from reports.pdf import generate_pdf
from reports.csv_report import generate_csv

SAMPLE_FILE = BASE_DIR / "data" / "sample_networks.json"


def analyze_samples():
    if not SAMPLE_FILE.exists():
        print("[!] Sample data file not found.")
        return

    with SAMPLE_FILE.open(encoding="utf-8") as file:
        networks = json.load(file)

    print("\n===== WI-FI SECURITY AUDIT =====\n")

    for network in networks:
        analysis = analyze_network(network)
        risk = calculate_risk(network)
        save_result(network, analysis, risk)

        print(f"Network: {network.get('ssid', '[Hidden]')}")
        print(f"Security: {network.get('security', 'Unknown')}")
        print(f"Risk: {risk['risk_score']}/100 ({risk['risk_level']})")

        for issue in analysis["issues"]:
            print(f"  [!] {issue}")

        for recommendation in analysis["recommendations"]:
            print(f"  [+] {recommendation}")

        print("-" * 45)

    print("[+] Sample audit completed and results saved.")


def view_history():
    history = get_history()

    if not history:
        print("\nNo saved audit results yet.")
        return

    counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0}

    for row in history:
        level = row[4].upper()
        if level in counts:
            counts[level] += 1

    print("\n========== AUDIT DASHBOARD ==========\n")
    print(f"Total saved records: {len(history)}")
    print(f"Low risk: {counts['LOW']}")
    print(f"Medium risk: {counts['MEDIUM']}")
    print(f"High risk: {counts['HIGH']}")

    print("\n========== RECENT AUDIT HISTORY ==========\n")

    for row in history[:10]:
        audit_id, ssid, security, score, level, timestamp = row
        print(f"ID: {audit_id} | Network: {ssid}")
        print(f"Security: {security} | Risk: {score}/100 ({level})")
        print(f"Audited at: {timestamp}")
        print("-" * 45)


def main():
    initialize_database()

    while True:
        show_banner()
        print("1. Live Wi-Fi scan")
        print("2. Analyze sample Wi-Fi networks")
        print("3. View saved audit history")
        print("4. Generate PDF report")
        print("5. Generate CSV report")
        print("6. Exit")

        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "1":
            scan_wifi()
        elif choice == "2":
            analyze_samples()
        elif choice == "3":
            view_history()
        elif choice == "4":
            generate_pdf()
        elif choice == "5":
            generate_csv()
        elif choice == "6":
            print("Exiting Wi-Fi Security Audit Tool. Goodbye!")
            break
        else:
            print("[!] Invalid option. Please choose 1-6.")

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nExiting safely.")
