import sqlite3
import hashlib
import re
from datetime import datetime
from zoneinfo import ZoneInfo

DATABASE = "plantcare.db"

IST = ZoneInfo("Asia/Kolkata")


# ---------------- DATABASE CONNECTION ----------------

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ---------------- PASSWORD HASHING ----------------

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------------- CREATE TABLES ----------------

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS plants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            species TEXT,
            location TEXT,
            watering_days INTEGER DEFAULT 7,
            fertilizer_days INTEGER DEFAULT 30,
            last_watered TEXT,
            last_fertilized TEXT,
            reminder_time TEXT DEFAULT '8:00',
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS care_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            plant_id INTEGER NOT NULL,
            action TEXT NOT NULL,
            date TEXT NOT NULL,
            FOREIGN KEY (plant_id) REFERENCES plants(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS diagnostic_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            plant_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            report TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (plant_id) REFERENCES plants(id)
        )
    """)

    try:
        cursor.execute(
            "ALTER TABLE users ADD COLUMN reminders_enabled INTEGER DEFAULT 1"
        )
    except sqlite3.OperationalError:
        pass

    try:
        cursor.execute(
            "ALTER TABLE plants ADD COLUMN reminder_time TEXT DEFAULT '8:00'"
        )
    except sqlite3.OperationalError:
        pass

    conn.commit()
    conn.close()


# ---------------- USER FUNCTIONS ----------------

def register_user(name, email, password):

    name = name.strip()
    email = email.strip().lower()

    # Extra safety check before database insertion
    if not re.fullmatch(
        r"[A-Za-z]+(?: [A-Za-z]+)*",
        name
    ):
        return "invalid_name"

    if not re.fullmatch(
        r"[A-Za-z0-9._%+-]+@gmail\.com",
        email
    ):
        return "invalid_email"

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users (name, email, password)
            VALUES (?, ?, ?)
            """,
            (
                name,
                email,
                hash_password(password)
            )
        )

        conn.commit()
        return "success"

    except sqlite3.IntegrityError:
        return "exists"

    finally:
        conn.close()


def login_user(email, password):

    email = email.strip().lower()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, name
        FROM users
        WHERE email = ? AND password = ?
        """,
        (
            email,
            hash_password(password)
        )
    )

    user = cursor.fetchone()

    conn.close()

    return user


# ---------------- PLANT FUNCTIONS ----------------

def add_plant(
    user_id,
    name,
    species,
    location,
    watering_days,
    fertilizer_days,
    reminder_time
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO plants
        (
            user_id,
            name,
            species,
            location,
            watering_days,
            fertilizer_days,
            last_watered,
            last_fertilized,
            reminder_time
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            name,
            species,
            location,
            watering_days,
            fertilizer_days,
            None,
            None,
            reminder_time
        )
    )

    conn.commit()
    conn.close()


def get_plants(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            user_id,
            name,
            species,
            location,
            watering_days,
            fertilizer_days,
            last_watered,
            last_fertilized,
            reminder_time
        FROM plants
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (user_id,)
    )

    plants = cursor.fetchall()

    conn.close()

    return plants


def delete_plant(plant_id, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM care_history
        WHERE plant_id = ?
        """,
        (plant_id,)
    )

    cursor.execute(
        """
        DELETE FROM plants
        WHERE id = ? AND user_id = ?
        """,
        (plant_id, user_id)
    )

    conn.commit()
    conn.close()


# ---------------- CARE FUNCTIONS ----------------

def get_today_ist():
    return str(datetime.now(IST).date())


def water_plant(plant_id, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    today = get_today_ist()

    cursor.execute(
        """
        UPDATE plants
        SET last_watered = ?
        WHERE id = ? AND user_id = ?
        """,
        (
            today,
            plant_id,
            user_id
        )
    )

    cursor.execute(
        """
        INSERT INTO care_history
        (plant_id, action, date)
        VALUES (?, ?, ?)
        """,
        (
            plant_id,
            "Watered",
            today
        )
    )

    conn.commit()
    conn.close()


def fertilize_plant(plant_id, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    today = get_today_ist()

    cursor.execute(
        """
        UPDATE plants
        SET last_fertilized = ?
        WHERE id = ? AND user_id = ?
        """,
        (
            today,
            plant_id,
            user_id
        )
    )

    cursor.execute(
        """
        INSERT INTO care_history
        (plant_id, action, date)
        VALUES (?, ?, ?)
        """,
        (
            plant_id,
            "Fertilized",
            today
        )
    )

    conn.commit()
    conn.close()


# ---------------- CARE HISTORY ----------------

def get_care_history(plant_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT action, date
        FROM care_history
        WHERE plant_id = ?
        ORDER BY id DESC
        """,
        (plant_id,)
    )

    history = cursor.fetchall()

    conn.close()

    return history


# ---------------- DIAGNOSTIC HISTORY ----------------

def save_diagnostic(user_id, plant_id, report):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO diagnostic_history
        (user_id, plant_id, date, report)
        VALUES (?, ?, ?, ?)
        """,
        (
            user_id,
            plant_id,
            get_today_ist(),
            report
        )
    )

    conn.commit()
    conn.close()


def get_diagnostic_history(user_id, plant_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    if plant_id is None:
        cursor.execute(
            """
            SELECT
                diagnostic_history.id,
                diagnostic_history.date,
                diagnostic_history.report,
                plants.name AS plant_name
            FROM diagnostic_history
            JOIN plants
                ON diagnostic_history.plant_id = plants.id
            WHERE diagnostic_history.user_id = ?
            ORDER BY diagnostic_history.id DESC
            """,
            (user_id,)
        )
    else:
        cursor.execute(
            """
            SELECT
                diagnostic_history.id,
                diagnostic_history.date,
                diagnostic_history.report,
                plants.name AS plant_name
            FROM diagnostic_history
            JOIN plants
                ON diagnostic_history.plant_id = plants.id
            WHERE diagnostic_history.user_id = ?
            AND diagnostic_history.plant_id = ?
            ORDER BY diagnostic_history.id DESC
            """,
            (
                user_id,
                plant_id
            )
        )

    history = cursor.fetchall()

    conn.close()

    return history


def delete_diagnostic(diagnostic_id, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM diagnostic_history
        WHERE id = ? AND user_id = ?
        """,
        (
            diagnostic_id,
            user_id
        )
    )

    conn.commit()
    conn.close()


def clear_all_diagnostics(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM diagnostic_history
        WHERE user_id = ?
        """,
        (user_id,)
    )

    conn.commit()
    conn.close()


# ---------------- SETTINGS ----------------

def get_user_settings(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT name, email, reminders_enabled
        FROM users
        WHERE id = ?
        """,
        (user_id,)
    )

    user = cursor.fetchone()

    conn.close()

    return user


def update_user_settings(
    user_id,
    name,
    reminders_enabled
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE users
        SET name = ?, reminders_enabled = ?
        WHERE id = ?
        """,
        (
            name,
            int(reminders_enabled),
            user_id
        )
    )

    conn.commit()
    conn.close()


def update_plant_reminder_time(
    plant_id,
    user_id,
    reminder_time
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE plants
        SET reminder_time = ?
        WHERE id = ? AND user_id = ?
        """,
        (
            reminder_time,
            plant_id
        )
    )

    conn.commit()
    conn.close()
