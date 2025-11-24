from flask import Flask, request, jsonify, render_template
import sqlite3
import datetime
import os

app = Flask(__name__)

DB_FILE = "attendance.db"


# --------------------------------------------
# DATABASE INIT
# --------------------------------------------
def init_db():
    if not os.path.exists(DB_FILE):
        conn = sqlite3.connect(DB_FILE)
        c = conn.cursor()

        c.execute('''
            CREATE TABLE students (
                student_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                department TEXT NOT NULL,
                year TEXT NOT NULL
            )
        ''')

        c.execute('''
            CREATE TABLE attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT NOT NULL,
                action TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')

        conn.commit()
        conn.close()
        print("Database created successfully!")


def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn


# --------------------------------------------
# ROUTES
# --------------------------------------------

@app.route("/")
def home():
    return render_template("dashboard.html")


# ---------------- ADD ONE STUDENT -----------
@app.route("/add-student", methods=["POST"])
def add_student():
    data = request.json

    student_id = data.get("student_id")
    name = data.get("name")
    department = data.get("department")
    year = data.get("year")

    if not (student_id and name and department and year):
        return jsonify({"status": "error", "message": "Missing fields"}), 400

    conn = get_db()
    c = conn.cursor()

    try:
        c.execute(
            "INSERT INTO students (student_id, name, department, year) VALUES (?, ?, ?, ?)",
            (student_id, name, department, year)
        )
        conn.commit()
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

    return jsonify({"status": "success", "message": "Student added successfully!"})


# ------------- ADD MULTIPLE STUDENTS --------
@app.route("/add-students", methods=["POST"])
def add_students_batch():
    data = request.json
    students = data.get("students", [])

    conn = get_db()
    c = conn.cursor()

    try:
        for st in students:
            c.execute(
                "INSERT INTO students (student_id, name, department, year) VALUES (?, ?, ?, ?)",
                (st["student_id"], st["name"], st["department"], st["year"])
            )

        conn.commit()
    except Exception as e:
        return jsonify({"status": "error", "message": "Invalid batch format: " + str(e)}), 500

    return jsonify({"status": "success", "message": "Students batch added!"})


# ---------------- GET STUDENTS --------------
@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db()
    c = conn.cursor()

    rows = c.execute("SELECT * FROM students").fetchall()
    students = [dict(row) for row in rows]

    return jsonify(students)


# ---------------- DELETE STUDENT ------------
@app.route("/student/<student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db()
    c = conn.cursor()

    c.execute("DELETE FROM students WHERE student_id=?", (student_id,))
    conn.commit()

    return jsonify({"status": "success", "message": f"Student {student_id} deleted!"})


# ---------------- CHECK-IN ------------------
@app.route("/checkin", methods=["POST"])
def checkin():
    data = request.json
    student_id = data.get("student_id")

    conn = get_db()
    c = conn.cursor()

    c.execute(
        "INSERT INTO attendance (student_id, action, timestamp) VALUES (?, ?, ?)",
        (student_id, "check_in", datetime.datetime.now().isoformat())
    )
    conn.commit()

    return jsonify({"status": "success", "message": "Check-in recorded"})


# ---------------- CHECK-OUT ------------------
@app.route("/checkout", methods=["POST"])
def checkout():
    data = request.json
    student_id = data.get("student_id")

    conn = get_db()
    c = conn.cursor()

    c.execute(
        "INSERT INTO attendance (student_id, action, timestamp) VALUES (?, ?, ?)",
        (student_id, "check_out", datetime.datetime.now().isoformat())
    )
    conn.commit()

    return jsonify({"status": "success", "message": "Check-out recorded"})


# ---------------- GET ATTENDANCE ------------
@app.route("/attendance", methods=["GET"])
def get_attendance():
    conn = get_db()
    c = conn.cursor()

    rows = c.execute("SELECT * FROM attendance ORDER BY id DESC").fetchall()
    attendance = [dict(r) for r in rows]

    return jsonify(attendance)


# --------------------------------------------
# RUN SERVER
# --------------------------------------------
if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)