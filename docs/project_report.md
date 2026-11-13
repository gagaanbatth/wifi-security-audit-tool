# Wi-Fi Security Audit Tool
## Project Report

## 1. Abstract

The Wi-Fi Security Audit Tool is a Python-based cybersecurity project designed to analyze basic wireless network security information, estimate risk levels, store audit results, and generate reports. It provides a command-line interface and a Flask-based web dashboard for reviewing audit results.

## 2. Objectives

- Analyze basic Wi-Fi security configurations.
- Identify potential encryption-related security concerns.
- Assign preliminary risk scores and risk levels.
- Store audit results in an SQLite database.
- Display audit history through a web dashboard.
- Generate PDF and CSV reports.

## 3. Technologies Used

- Python
- Flask
- SQLite
- HTML and CSS
- JavaScript and Chart.js
- pytest
- Graphviz

## 4. System Modules

1. Wi-Fi Scanner
2. Network Data Parser
3. Security Analyzer
4. Risk Scoring Engine
5. SQLite Database
6. Flask Web Dashboard
7. PDF Report Generator
8. CSV Report Generator

## 5. System Architecture

The system combines a command-line interface and a Flask web dashboard with network input, security analysis, risk scoring, database storage, and report-generation components.

The architecture diagram is saved at `docs/architecture.png`.

## 6. Methodology

The project follows a modular development approach. Each major function is implemented in a separate Python module to make the system easier to maintain, test, and extend.

### 6.1 Input Collection

The application supports sample network data for demonstration and includes a live Wi-Fi scanning component. Live scanning depends on a compatible wireless interface and suitable system permissions.

### 6.2 Network Security Analysis

The security analyzer examines supplied network information and identifies potential concerns associated with reported wireless security configurations.

### 6.3 Risk Scoring

The risk scoring module applies predefined rules to assign a numerical score and corresponding risk category. These scores are preliminary estimates and should not be treated as a guarantee of network security.

### 6.4 Database Storage

SQLite stores audit results, including network information, risk scores, risk categories, and audit timestamps. Stored records support audit-history viewing and report generation.

### 6.5 Dashboard and Reports

The Flask dashboard presents audit statistics and saved results through a local web interface. The report modules export saved audit history to PDF and CSV formats.

## 7. Workflow Diagram

The workflow diagram illustrates application startup, option selection, network-data analysis, risk calculation, database storage, and viewing or exporting audit results.

The flowchart is saved at `docs/project_flowchart.png`.

## 8. Testing and Results

The automated test suite completed with 29 passing tests in the latest recorded run. The tests cover:

- Risk scoring for different security configurations.
- Security analyzer behavior and handling of missing information.
- Database initialization, storage, and retrieval.
- PDF and CSV report generation, including empty-history cases.

These results demonstrate that the tested modules behaved as expected under the test conditions. They do not independently establish that every live wireless scanning or dashboard workflow works end to end.

## 9. Limitations

- Live wireless scanning depends on compatible wireless hardware and virtual-machine configuration.
- Risk scores are rule-based estimates rather than a complete professional security assessment.
- Sample network data is used to demonstrate the analysis workflow when live scanning is unavailable.

## 10. Future Scope

- Improve wireless hardware compatibility.
- Add more security checks.
- Expand dashboard filtering and reporting.
- Improve validation and handling of scan results.
- Add further automated integration tests.

## 11. Conclusion

The project demonstrates a modular approach to basic Wi-Fi security analysis, risk scoring, audit-history storage, dashboard visualization, and report generation. It provides a foundation for further development of wireless security auditing capabilities.

## 12. Project Evidence

Screenshots demonstrating the command-line application, sample audit, dashboard, audit history, PDF report, and automated test results are stored in `docs/screenshots/`.

The latest recorded automated test result was 29 passing tests.

