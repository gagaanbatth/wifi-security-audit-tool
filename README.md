# Wi-Fi Security Audit Tool

A Python-based cybersecurity project for performing basic Wi-Fi security analysis, estimating risk levels, storing audit results, and generating reports through a local web dashboard.

## Project Overview

The Wi-Fi Security Audit Tool evaluates reported wireless security types using a rule-based scoring system. It provides a command-line interface and a Flask web dashboard to review audit results, view risk distributions, and export reports.

**Important:** Risk scores are preliminary estimates based on configured rules. They do not guarantee that a network is secure or insecure.

## Features

- **Security analysis:** Identifies basic encryption-related issues.
- **Risk scoring:** Assigns a score from 0 to 100 and classifies results as LOW, MEDIUM, or HIGH.
- **Sample networks:** Demonstrates the analysis workflow using sample data.
- **SQLite database:** Stores audit results and provides audit history.
- **Web dashboard:** Displays audit statistics, a risk chart, and saved records.
- **PDF reports:** Exports saved audit history as a PDF.
- **CSV reports:** Exports saved audit history as a CSV file.
- **Automated tests:** Uses pytest to verify scoring, analysis, database operations, and report generation.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML and CSS
- JavaScript
- Chart.js
- ReportLab
- pytest

## Project Structure

```text
wifi-security-audit/
├── analyzer/
│   ├── score.py
│   └── security_check.py
├── data/
│   └── sample_networks.json
├── database/
│   └── database.py
├── output/
│   ├── wifi_audit.db
│   ├── wifi_audit_report.pdf
│   └── wifi_audit_report.csv
├── reports/
│   ├── pdf.py
│   └── csv_report.py
├── scanner/
├── utils/
├── web/
│   ├── app.py
│   ├── templates/
│   └── static/
├── demo_score.py
├── demo_analyzer.py
├── demo_database.py
├── test_score.py
├── test_security_check.py
├── test_database.py
├── test_reports.py
├── main.py
└── requirements.txt
```

This structure summarizes the main modules; individual folders may contain additional files.

## Requirements

- Python 3
- pip
- The packages listed in `requirements.txt`
- A modern web browser

Live wireless scanning requires a compatible wireless interface and suitable driver support.

## Installation

Clone or copy the project onto your machine, then enter the project directory:

```bash
cd wifi-security-audit
```

Install the project dependencies:

```bash
python3 -m pip install -r requirements.txt
```

If your system uses a Python virtual environment, activate it before installing dependencies.

## Running the Command-Line Application

```bash
python3 main.py
```

The menu provides options for live scanning, sample analysis, audit history, PDF reports, and CSV reports.

Live scanning may report that no wireless interface is detected when Kali Linux is running in VirtualBox without access to a compatible wireless adapter.

## Running the Web Dashboard

```bash
python3 web/app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

Keep the Flask terminal open while using the dashboard.

## Running Automated Tests

Run the complete test suite:

```bash
python3 -m pytest -v
```

The project has passed 29 automated tests covering risk scoring, security analysis, database operations, and PDF/CSV report generation at the time of writing.

Rerun the tests after making changes to verify the current code.

## Risk Scoring

The rule-based scoring system uses the reported security type to produce a preliminary score:

| Security type | Example score | Example level |
|---|---:|---|
| Open | 70 | HIGH |
| WEP | 80 | HIGH |
| WPA | 50 | MEDIUM |
| WPA2 | 15 | LOW |
| WPA3 | 5 | LOW |
| Unknown | 40 | MEDIUM |

These scores are illustrative rules used by this project, not standardized security ratings. Actual security also depends on password strength, router configuration, firmware, device behavior, and other factors.

## Limitations

- Sample analysis does not establish the real security state of a live network.
- Live scanning depends on wireless hardware, drivers, and operating-system permissions.
- VirtualBox may expose only virtual Ethernet interfaces.
- The current scoring model is rule-based and does not perform a complete penetration test.
- WPA2 or WPA3 does not automatically guarantee that a network is secure.
- The dashboard is intended for local use unless additional deployment security is implemented.

## Future Improvements

- Improve wireless interface detection and live scanning support.
- Add more detailed configuration checks where supported by collected data.
- Expand test coverage and error handling.
- Improve dashboard search and filtering.
- Add clearer findings and recommendations to exported reports.
- Prepare additional documentation and deployment instructions.

## Responsible Use

Use this tool only on networks you own or have explicit permission to assess. Do not attempt to access, disrupt, or test networks without authorization.

## Author

Developed as a cybersecurity learning and college project.

