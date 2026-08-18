"""SQLite storage for field readings and irrigation events."""
import sqlite3

DB_NAME = "agriculture.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_connection() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                field_id TEXT,
                timestamp TEXT,
                soil_moisture REAL,
                temperature REAL,
                humidity REAL,
                pump_status TEXT
            )"""
        )


def save_reading(reading, pump_status):
    with get_connection() as conn:
        conn.execute(
            """INSERT INTO readings
               (field_id, timestamp, soil_moisture, temperature, humidity, pump_status)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                reading["field_id"],
                reading["timestamp"],
                reading["soil_moisture"],
                reading["temperature"],
                reading["humidity"],
                pump_status,
            ),
        )


def get_recent(limit=30):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM readings ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(row) for row in rows]
