import sqlite3
from pathlib import Path


# Database location
DB_PATH = (
    Path(__file__).parent
    / "database"
    / "maintenance.db"
)


def create_table():

    # Create database folder if it doesn't exist
    DB_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS maintenance_complaints (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            complaint TEXT NOT NULL,

            category TEXT NOT NULL CHECK(
                category IN (
                    'Electrical',
                    'Mechanical',
                    'Sensor',
                    'Unknown'
                )
            ),

            priority TEXT NOT NULL CHECK(
                priority IN (
                    'Low',
                    'Medium',
                    'High'
                )
            ),

            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,

            explanation TEXT NOT NULL DEFAULT ''
        )
    """)

    columns = {
        row[1]
        for row in cursor.execute(
            "PRAGMA table_info(maintenance_complaints)"
        )
    }
    if "explanation" not in columns:
        cursor.execute("""
            ALTER TABLE maintenance_complaints
            ADD COLUMN explanation TEXT NOT NULL DEFAULT ''
        """)

    connection.commit()

    connection.close()


def save_complaint(result):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO maintenance_complaints
        (
            complaint,
            category,
            priority,
            explanation
        )

        VALUES (?, ?, ?, ?)
    """, (
        result["complaint"],
        result["category"],
        result["priority"],
        result["explanation"]
    ))

    connection.commit()

    record_id = cursor.lastrowid

    connection.close()

    return record_id


def get_all_complaints():

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, complaint, category, priority, created_at, explanation
        FROM maintenance_complaints
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records