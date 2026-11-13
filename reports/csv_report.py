
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from database.database import get_history


def generate_csv():
    output_file = Path("output/wifi_audit_report.csv")
    output_file.parent.mkdir(parents=True, exist_ok=True)

    history = get_history()

    with output_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ID",
            "Network",
            "Security",
            "Risk Score",
            "Risk Level",
            "Audit Time",
        ])

        writer.writerows(history)

    print(f"[+] CSV report created: {output_file.resolve()}")


if __name__ == "__main__":
    generate_csv()
