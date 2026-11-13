import csv

import pytest
from pypdf import PdfReader

import reports.pdf as pdf_report
import reports.csv_report as csv_report


SAMPLE_HISTORY = [
    (101, "Test_WPA2", "WPA2", 15, "LOW", "2026-10-26 10:00:00"),
    (102, "Test_Open", "OPEN", 70, "HIGH", "2026-10-26 10:05:00"),
]


@pytest.fixture
def temporary_reports(tmp_path, monkeypatch):
    """Redirect report output and database history to test data."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(pdf_report, "get_history", lambda: SAMPLE_HISTORY)
    monkeypatch.setattr(csv_report, "get_history", lambda: SAMPLE_HISTORY)
    return tmp_path


def test_csv_report_is_created(temporary_reports):
    csv_report.generate_csv()

    output = temporary_reports / "output" / "wifi_audit_report.csv"
    assert output.exists()

    with output.open(newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    assert rows[0] == [
        "ID", "Network", "Security", "Risk Score", "Risk Level", "Audit Time"
    ]
    assert rows[1][1] == "Test_WPA2"
    assert rows[1][3] == "15"
    assert rows[2][1] == "Test_Open"


def test_pdf_report_is_created(temporary_reports):
    pdf_report.generate_pdf()

    output = temporary_reports / "output" / "wifi_audit_report.pdf"
    assert output.exists()
    assert output.stat().st_size > 0

    reader = PdfReader(str(output))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)

    assert "Wi-Fi Security Audit Report" in text
    assert "Test_WPA2" in text
    assert "Test_Open" in text
    assert "preliminary estimates" in text


def test_csv_report_handles_empty_history(temporary_reports, monkeypatch):
    monkeypatch.setattr(csv_report, "get_history", lambda: [])
    csv_report.generate_csv()

    output = temporary_reports / "output" / "wifi_audit_report.csv"

    with output.open(newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))

    assert len(rows) == 1
    assert rows[0][0] == "ID"


def test_pdf_report_handles_empty_history(temporary_reports, monkeypatch):
    monkeypatch.setattr(pdf_report, "get_history", lambda: [])
    pdf_report.generate_pdf()

    output = temporary_reports / "output" / "wifi_audit_report.pdf"
    reader = PdfReader(str(output))
    text = "\n".join(page.extract_text() or "" for page in reader.pages)

    assert "No saved audit results found." in text
