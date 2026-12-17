
import sqlite3

conn = sqlite3.connect("students.db")

conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    full_name TEXT NOT NULL,
    class_name TEXT NOT NULL,
    major TEXT NOT NULL
)
""")

students = [
    ("SV001", "Nguyen Van An", "CNTT01",
     "Cong nghe thong tin"),
    ("SV002", "Tran Thi Binh", "CNTT01",
     "Cong nghe thong tin"),
    ("SV003", "Le Van Cuong", "ATTT01",
     "An toan thong tin"),
    ("SV004", "Pham Thi Dung", "ATTT01",
     "An toan thong tin"),
    ("SV005", "Hoang Van Em", "HTTT01",
     "He thong thong tin")
]

conn.executemany("""
INSERT OR REPLACE INTO students
(student_id, full_name, class_name, major)
VALUES (?, ?, ?, ?)
""", students)

conn.commit()
conn.close()

print("Khoi tao co so du lieu thanh cong!")
