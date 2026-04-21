import sqlite3
import os

DB_PATH = "app/database/ml-monitoring.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # return dict-like rows
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Table for storing incoming data 
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS incoming_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Table for logging drift results
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS drift_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        drift_detected BOOLEAN,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Table for model performance logs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS model_performance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        accuracy REAL,
        precision REAL,
        recall REAL,
        f1 REAL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def insert_data(data: str):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO incoming_data (data) VALUES (?)",
        (data,)
    )

    conn.commit()
    conn.close()

def log_drift(drift: bool):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO drift_logs (drift_detected) VALUES (?)",
        (drift,)
    )

    conn.commit()
    conn.close()


def log_performance(acc, prec, rec, f1):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO model_performance (accuracy, precision, recall, f1)
        VALUES (?, ?, ?, ?)
    """, (acc, prec, rec, f1))

    conn.commit()
    conn.close()