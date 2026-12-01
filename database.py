import sqlite3

def connect_db():
    conn = sqlite3.connect("attendance.db")
    return conn


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            card_id TEXT UNIQUE NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS lectures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            lecture_date TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            lecture_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT NOT NULL,
            UNIQUE(student_id, lecture_id),
            FOREIGN KEY (student_id) REFERENCES students(id),
            FOREIGN KEY (lecture_id) REFERENCES lectures(id)
        )
    """)

    conn.commit()
    conn.close()
def add_student(name, card_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, card_id)
        VALUES (?, ?)
    """, (name, card_id))

    conn.commit()
    conn.close()

    return "Student added successfully"
def get_student_by_card(card_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE card_id = ?",
        (card_id,)
    )

    student = cursor.fetchone()
    conn.close()

    return student
from datetime import datetime, timezone, timedelta
import sqlite3

def register_attendance(card_id, lecture_id):
    conn = connect_db()
    cursor = conn.cursor()

    student = get_student_by_card(card_id)

    if student is None:
        conn.close()
        return "Student not found"

    now = datetime.now(timezone(timedelta(hours=3)))

    try:
        cursor.execute("""
            INSERT INTO attendance
            (student_id, lecture_id, date, time, status)
            VALUES (?, ?, ?, ?, ?)
        """, (
            student[0],
            lecture_id,
            now.strftime("%Y-%m-%d"),
            now.strftime("%H:%M:%S"),
            "Present"
        ))

        conn.commit()
        return "Attendance registered successfully"

    except sqlite3.IntegrityError:
        return "Attendance already registered"

    finally:
        conn.close()
def add_lecture(course_name, lecture_date):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO lectures (course_name, lecture_date)
        VALUES (?, ?)
    """, (course_name, lecture_date))

    conn.commit()
    conn.close()

    return "Lecture added successfully"


def get_all_attendance():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT students.name, students.card_id, lectures.course_name,
               attendance.date, attendance.time, attendance.status
        FROM attendance
        JOIN students ON attendance.student_id = students.id
        JOIN lectures ON attendance.lecture_id = lectures.id
        ORDER BY attendance.date DESC, attendance.time DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def get_all_lectures():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, course_name, lecture_date FROM lectures ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows
