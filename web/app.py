

import json
import sqlite3
import sys
from pathlib import Path

from flask import Flask, jsonify, render_template, send_file
BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_FILE = BASE_DIR / "output" / "wifi_audit.db"
SAMPLE_FILE = BASE_DIR / "data" / "sample_networks.json"

sys.path.insert(0, str(BASE_DIR))

from analyzer.security_check import analyze_network
from analyzer.score import calculate_risk
from database.database import save_result
from reports.pdf import generate_pdf
from reports.csv_report import generate_csv

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "web" / "templates"),
    static_folder=str(BASE_DIR / "web" / "static"),
)


def get_audit_data():
    if not DATABASE_FILE.exists():
        return []

    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row

    try:
        rows = connection.execute(
            """
            SELECT id, ssid, security, signal, channel,
                   risk_score, risk_level, audited_at
            FROM audit_results
            ORDER BY id DESC
            """
        ).fetchall()

        return [dict(row) for row in rows]
    finally:
        connection.close()


@app.route("/")
def dashboard():
    return render_template("index.html")


@app.route("/api/audits")
def audits_api():
    records = get_audit_data()

    counts = {
        "total": len(records),
        "low": sum(
            1 for record in records
            if str(record.get("risk_level", "")).upper() == "LOW"
        ),
        "medium": sum(
            1 for record in records
            if str(record.get("risk_level", "")).upper() == "MEDIUM"
        ),
        "high": sum(
            1 for record in records
            if str(record.get("risk_level", "")).upper() == "HIGH"
        ),
    }

    return jsonify({
        "counts": counts,
        "records": records,
        "data_note": "Records may include fictional sample networks.",
    })


@app.route("/api/audit-samples", methods=["POST"])
def audit_samples():
    if not SAMPLE_FILE.exists():
        return jsonify({"message": "Sample data file not found."}), 404

    try:
        with SAMPLE_FILE.open(encoding="utf-8") as file:
            networks = json.load(file)

        for network in networks:
            analysis = analyze_network(network)
            risk = calculate_risk(network)
            save_result(network, analysis, risk)

        return jsonify({
            "message": f"Sample audit completed. Processed {len(networks)} fictional sample networks."
        })
    except Exception:
        app.logger.exception("Sample audit failed")
        return jsonify({
            "message": "Sample audit failed. Check the Flask terminal for details."
        }), 500



@app.route("/api/report/pdf", methods=["POST"])
def pdf_report():
    try:
        generate_pdf()
        report_path = BASE_DIR / "output" / "wifi_audit_report.pdf"

        return send_file(
            report_path,
            as_attachment=True,
            download_name="wifi_audit_report.pdf",
            mimetype="application/pdf",
        )
    except Exception:
        app.logger.exception("PDF report generation failed")
        return jsonify({
            "message": "PDF generation failed. Check the Flask terminal."
        }), 500



@app.route("/api/report/csv", methods=["POST"])
def csv_report():
    try:
        generate_csv()
        report_path = BASE_DIR / "output" / "wifi_audit_report.csv"

        return send_file(
            report_path,
            as_attachment=True,
            download_name="wifi_audit_report.csv",
            mimetype="text/csv",
        )
    except Exception:
        app.logger.exception("CSV report generation failed")
        return jsonify({
            "message": "CSV generation failed. Check the Flask terminal."
        }), 500


if __name__ == "__main__":
    if not DATABASE_FILE.exists():
        print(f"[!] Database not found: {DATABASE_FILE}")
        sys.exit(1)

    print("[+] Starting Wi-Fi Security Audit dashboard")
    print("[+] Open http://127.0.0.1:5000 in your browser")
    app.run(host="127.0.0.1", port=5000, debug=False)

