import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parent / "employees.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_db_connection()
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                mobile TEXT NOT NULL,
                department TEXT NOT NULL,
                joining_date TEXT NOT NULL,
                salary REAL NOT NULL
            )
        """)
        connection.commit()
    finally:
        connection.close()
