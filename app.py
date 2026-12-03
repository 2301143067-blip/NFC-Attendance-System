from auth import admin_required
from flask import Flask, render_template, request
from database import create_tables, register_attendance, get_all_attendance, add_student, add_lecture, get_all_lectures

app = Flask(__name__)

create_tables()


@app.route("/")
def home():
    return render_template("index.html", lectures=get_all_lectures())


@app.route("/attendance", methods=["POST"])
def attendance():
    card_id = request.form.get("card_id")
    lecture_id = request.form.get("lecture_id")

    try:
        lecture_id = int(lecture_id)
    except (ValueError, TypeError):
        return "Invalid Lecture ID"

    result = register_attendance(card_id, lecture_id)

    return f"""
        <h2>{result}</h2>
        <a href="/">Back to Home</a>
    """


@app.route("/records")
@admin_required
def records():
    data = get_all_attendance()
    return render_template("records.html", records=data)


@app.route("/manage")
@admin_required
def manage():
    return render_template("manage.html")


@app.route("/add_student", methods=["POST"])
@admin_required
def add_student_route():
    name = request.form.get("name")
    card_id = request.form.get("card_id")
    try:
        result = add_student(name, card_id)
    except Exception:
        result = "Could not add student (card ID may already exist)"
    return f"""
        <h2>{result}</h2>
        <a href="/manage">Back</a>
    """


@app.route("/add_lecture", methods=["POST"])
@admin_required
def add_lecture_route():
    course_name = request.form.get("course_name")
    lecture_date = request.form.get("lecture_date")
    result = add_lecture(course_name, lecture_date)
    return f"""
        <h2>{result}</h2>
        <a href="/manage">Back</a>
    """


if __name__ == "__main__":
    app.run(debug=True)
