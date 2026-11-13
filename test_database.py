
import sqlite3
import tempfile
from pathlib import Path

import pytest

import database.database as db


@pytest.fixture
def temporary_database(monkeypatch, tmp_path):
    """Use a separate database for every test."""
    test_db = tmp_path / "test_wifi_audit.db"
    monkeypatch.setattr(db, "DB_PATH", test_db)

    db.initialize_database()
    return test_db


def test_database_is_created(temporary_database):
    assert temporary_database.exists()


def test_save_and_retrieve_audit(temporary_database):
    network = {
        "ssid": "Test_Network",
        "security": "WPA2",
        "signal": 75,
        "channel": 6,
    }

    analysis = {}
    risk = {
        "risk_score": 15,
        "risk_level": "LOW",
    }

    db.save_result(network, analysis, risk)
    history = db.get_history()

    assert len(history) == 1

    row = history[0]
    assert row[1] == "Test_Network"
    assert row[2] == "WPA2"
    assert row[3] == 15
    assert row[4] == "LOW"
    assert row[5] is not None


def test_multiple_audits_are_saved(temporary_database):
    for index in range(3):
        network = {
            "ssid": f"Network_{index}",
            "security": "WPA2",
            "signal": 70,
            "channel": 1,
        }
        risk = {"risk_score": 15, "risk_level": "LOW"}
        db.save_result(network, {}, risk)

    history = db.get_history()

    assert len(history) == 3


def test_history_returns_newest_record_first(temporary_database):
    for name in ("First_Network", "Second_Network"):
        db.save_result(
            {"ssid": name, "security": "WPA2"},
            {},
            {"risk_score": 15, "risk_level": "LOW"},
        )

    history = db.get_history()

    assert history[0][1] == "Second_Network"
    assert history[1][1] == "First_Network"


def test_default_network_values_are_saved(temporary_database):
    db.save_result(
        {},
        {},
        {"risk_score": 40, "risk_level": "MEDIUM"},
    )

    row = db.get_history()[0]

    assert row[1] == "[Hidden]"
    assert row[2] == "Unknown"
    assert row[3] == 40
    assert row[4] == "MEDIUM"

