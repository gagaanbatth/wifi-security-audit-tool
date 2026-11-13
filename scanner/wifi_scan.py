

import json
import shutil
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_FILE = BASE_DIR / "data" / "sample_networks.json"


def get_wireless_interfaces():
    if not shutil.which("iw"):
        return []

    result = subprocess.run(
        ["iw", "dev"],
        capture_output=True,
        text=True,
        check=False,
    )

    interfaces = []

    for line in result.stdout.splitlines():
        line = line.strip()

        if line.startswith("Interface "):
            interfaces.append(line.split(maxsplit=1)[1])

    return interfaces


def scan_wifi():
    print("\n===== WI-FI SCANNER =====\n")

    interfaces = get_wireless_interfaces()

    if not interfaces:
        print("[!] No wireless interface detected in Kali Linux.")
        print("[i] VirtualBox currently exposes virtual Ethernet.")
        print("[i] No live Wi-Fi scan was performed.")
        return []

    if not shutil.which("nmcli"):
        print("[!] nmcli is not installed.")
        return []

    result = subprocess.run(
        [
            "nmcli",
            "-t",
            "-f",
            "IN-USE,SSID,BSSID,CHAN,SIGNAL,SECURITY",
            "device",
            "wifi",
            "list",
        ],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )

    if result.returncode != 0:
        print("[!] Scan failed:", result.stderr.strip())
        return []

    if not result.stdout.strip():
        print("[!] No networks returned by NetworkManager.")
        return []

    print(result.stdout)
    return result.stdout.splitlines()


def load_sample_networks():
    if not SAMPLE_FILE.exists():
        print("[!] Sample data file not found.")
        return []

    with SAMPLE_FILE.open(encoding="utf-8") as file:
        networks = json.load(file)

    print("[i] Loaded fictional sample data, not live scan results.")
    return networks


if __name__ == "__main__":
    scan_wifi()
