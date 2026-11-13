
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "output" / "wifi_audit.db"


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS audit_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ssid TEXT NOT NULL,
                security TEXT,
                signal INTEGER,
                channel TEXT,
                risk_score INTEGER NOT NULL,
                risk_level TEXT NOT NULL,
                audited_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
    print(f"[+] Database ready: {DB_PATH}")


def save_result(network, analysis, risk):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO audit_results
            (ssid, security, signal, channel, risk_score, risk_level)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            network.get("ssid", "[Hidden]"),
            network.get("security", "Unknown"),
            network.get("signal", 0),
            str(network.get("channel", "Unknown")),
            risk["risk_score"],
            risk["risk_level"],
        ))


def get_history():
    with get_connection() as connection:
        return connection.execute("""
            SELECT id, ssid, security, risk_score, risk_level, audited_at
            FROM audit_results
            ORDER BY id DESC
        """).fetchall()
