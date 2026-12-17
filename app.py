import sqlite3
import re
from flask import Flask, render_template, request
app = Flask(__name__)
DATABASE = "students.db"
def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn
def validate_student_id(student_id):
    if not student_id:
        return False

    return bool(
        re.fullmatch(r"[A-Za-z0-9]{1,10}", student_id)
    )
def find_student(student_id):
    conn = get_connection()

    try:
        cur = conn.execute(
            """
            SELECT student_id, full_name,
                   class_name, major
            FROM students
            WHERE student_id = ?
            """,
            (student_id,)
        )

        return cur.fetchone()

    finally:
        conn.close()
@app.route("/", methods=["GET", "POST"])
def index():
    student = None
    message = ""

    if request.method == "POST":
        student_id = request.form.get(
            "student_id", ""
        )

        if not validate_student_id(student_id):
            message = "Mã sinh viên không hợp lệ."

        else:
            try:
                student = find_student(student_id)

                if student is None:
                    message = "Không tìm thấy sinh viên."

            except sqlite3.Error:
                app.logger.exception(
                    "Database operation failed"
                )
                message = "Hệ thống đang gặp sự cố."

    return render_template(
        "index.html",
        student=student,
        message=message
    )
if __name__ == "__main__":
    app.run(debug=False)
