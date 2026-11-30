from flask import Flask, render_template, request
from database import create_tables, register_attendance

app = Flask(__name__)

create_tables()

@app.route("/")
def home():
    return render_template("index.html")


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


if __name__ == "__main__":
    app.run(debug=True)
