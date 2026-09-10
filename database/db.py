from __future__ import annotations

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "smart_home.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    connection = get_connection()
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aggregated_power REAL NOT NULL,
            voltage REAL NOT NULL,
            current REAL NOT NULL,
            power REAL NOT NULL,
            appliance TEXT NOT NULL,
            confidence REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    connection.commit()
    connection.close()


def save_prediction(data: dict) -> int:
    connection = get_connection()
    cursor = connection.execute(
        """
        INSERT INTO predictions (
            aggregated_power,
            voltage,
            current,
            power,
            appliance,
            confidence
        ) VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            float(data["aggregated_power"]),
            float(data["voltage"]),
            float(data["current"]),
            float(data["power"]),
            str(data["appliance"]),
            float(data["confidence"]),
        ),
    )
    connection.commit()
    prediction_id = cursor.lastrowid
    connection.close()
    return prediction_id


def get_prediction_history(limit: int = 10):
    connection = get_connection()
    rows = connection.execute(
        """
        SELECT id, aggregated_power, voltage, current, power, appliance, confidence, created_at
        FROM predictions
        ORDER BY id DESC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    connection.close()
    return [dict(row) for row in rows]
