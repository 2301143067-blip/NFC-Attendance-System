import sqlite3
from contextlib import closing
from datetime import datetime, timezone, timedelta


def connect_db():
    return sqlite3.connect("attendance.db", timeout=10)


def create_tables():
    with closing(connect_db()) as conn, conn:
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


def add_student(name, card_id):
    try:
        with closing(connect_db()) as conn, conn:
            conn.execute(
                "INSERT INTO students (name, card_id) VALUES (?, ?)",
                (name, card_id),
            )
        return "Student added successfully"
    except sqlite3.IntegrityError:
        return "Card ID already exists"


def get_student_by_card(card_id):
    with closing(connect_db()) as conn:
        return conn.execute(
            "SELECT * FROM students WHERE card_id = ?",
            (card_id,),
        ).fetchone()


def register_attendance(card_id, lecture_id):
    student = get_student_by_card(card_id)

    if student is None:
        return "Student not found"

    now = datetime.now(timezone(timedelta(hours=3)))

    try:
        with closing(connect_db()) as conn, conn:
            conn.execute(
                """
                INSERT INTO attendance
                (student_id, lecture_id, date, time, status)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    student[0],
                    lecture_id,
                    now.strftime("%Y-%m-%d"),
                    now.strftime("%H:%M:%S"),
                    "Present",
                ),
            )
        return "Attendance registered successfully"
    except sqlite3.IntegrityError:
        return "Attendance already registered"


def add_lecture(course_name, lecture_date):
    with closing(connect_db()) as conn, conn:
        conn.execute(
            "INSERT INTO lectures (course_name, lecture_date) VALUES (?, ?)",
            (course_name, lecture_date),
        )
    return "Lecture added successfully"


def get_all_attendance():
    with closing(connect_db()) as conn:
        return conn.execute("""
            SELECT students.name, students.card_id, lectures.course_name,
                   attendance.date, attendance.time, attendance.status
            FROM attendance
            JOIN students ON attendance.student_id = students.id
            JOIN lectures ON attendance.lecture_id = lectures.id
            ORDER BY attendance.date DESC, attendance.time DESC
        """).fetchall()


def get_all_lectures():
    with closing(connect_db()) as conn:
        return conn.execute(
            "SELECT id, course_name, lecture_date FROM lectures ORDER BY id DESC"
        ).fetchall()
