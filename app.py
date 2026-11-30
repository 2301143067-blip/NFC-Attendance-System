from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>NFC Attendance System</h1>
    <p>Welcome to the attendance system.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
