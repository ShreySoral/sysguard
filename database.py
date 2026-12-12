
import sqlite3
import csv

from contextlib import closing
from datetime import datetime
from config import APP_DIR


DB_FILE = APP_DIR / "sysguard.db"


def initialize_database():

    with closing(sqlite3.connect(DB_FILE)) as conn:

        with conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS system_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    cpu REAL NOT NULL,
                    ram REAL NOT NULL,
                    disk REAL NOT NULL,
                    health TEXT NOT NULL
                )
            """)


def save_record(stats, health):

    timestamp = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with closing(sqlite3.connect(DB_FILE)) as conn:

        with conn:

            conn.execute("""
                INSERT INTO system_history
                (timestamp, cpu, ram, disk, health)
                VALUES (?, ?, ?, ?, ?)
            """, (
                timestamp,
                stats["cpu_usage"],
                stats["ram_percent"],
                stats["disk_percent"],
                health
            ))


def get_history(limit=500):

    with closing(sqlite3.connect(DB_FILE)) as conn:

        cursor = conn.execute("""
            SELECT timestamp, cpu, ram, disk, health
            FROM system_history
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        return cursor.fetchall()


def get_statistics():

    with closing(sqlite3.connect(DB_FILE)) as conn:

        cursor = conn.execute("""
            SELECT
                COUNT(*),
                AVG(cpu),
                AVG(ram),
                AVG(disk)
            FROM system_history
        """)

        result = cursor.fetchone()

    return {
        "records": result[0],
        "average_cpu": round(result[1] or 0, 2),
        "average_ram": round(result[2] or 0, 2),
        "average_disk": round(result[3] or 0, 2)
    }


def clear_history():

    with closing(sqlite3.connect(DB_FILE)) as conn:

        with conn:

            conn.execute("DELETE FROM system_history")


def export_history_csv(filename):

    with closing(sqlite3.connect(DB_FILE)) as conn:

        cursor = conn.execute("""
            SELECT timestamp, cpu, ram, disk, health
            FROM system_history
            ORDER BY id DESC
        """)

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Timestamp",
                "CPU (%)",
                "RAM (%)",
                "Disk (%)",
                "Health"
            ])

            writer.writerows(cursor)
