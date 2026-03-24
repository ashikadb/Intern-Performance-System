import sqlite3

DB_NAME = "interns.db"


def create_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS performance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        office_id TEXT,
        attendance_date TEXT,
        tasks_assigned INTEGER,
        tasks_completed INTEGER,
        task_description TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        name TEXT,
        office_id TEXT PRIMARY KEY,
        domain TEXT,
        role TEXT,
        password TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_data(name, office_id, attendance_date, assigned, completed, description):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO performance (name, office_id, attendance_date, tasks_assigned, tasks_completed, task_description)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, office_id, attendance_date, assigned, completed, description))

    conn.commit()
    conn.close()


def fetch_data():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM performance ORDER BY timestamp DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows


def register_user(name, office_id, domain, role, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?)", 
                   (name, office_id, domain, role, password))

    conn.commit()
    conn.close()


def login_user(office_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE office_id=?", (office_id,))
    user = cursor.fetchone()

    conn.close()
    return user