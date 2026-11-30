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
