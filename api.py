"""Small REST API for the Student Result Calculator.

Python standard library only: http.server for the HTTP layer and sqlite3 for
storage. Reuses calculate() from student_result.py so the grade rules live in
one place.

Run:  python api.py     (listens on http://127.0.0.1:8000)

Endpoints:
  GET    /students        list every student, highest percentage first
  GET    /students/<id>   one student
  POST   /students        body {"name": "...", "marks": [5 marks 0-100]}
  DELETE /students/<id>   remove one student
"""

import json
import re
import sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from student_result import calculate, create_database

DATABASE = "students.db"
ROUTES = re.compile(r"^/students(?:/(\d+))?$")


def connect():
    con = sqlite3.connect(DATABASE)
    con.row_factory = sqlite3.Row
    return con


def list_students():
    with closing(connect()) as con:
        rows = con.execute(
            "SELECT id, name, total, percentage, grade FROM students ORDER BY percentage DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def get_student(student_id):
    with closing(connect()) as con:
        row = con.execute(
            "SELECT id, name, total, percentage, grade FROM students WHERE id = ?",
            (student_id,),
        ).fetchone()
    return dict(row) if row else None


def add_student(payload):
    name = payload.get("name")
    marks = payload.get("marks")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("name is required")
    if (
        not isinstance(marks, list)
        or len(marks) != 5
        or not all(isinstance(m, int) and not isinstance(m, bool) and 0 <= m <= 100 for m in marks)
    ):
        raise ValueError("marks must be a list of 5 integers between 0 and 100")
    total, percentage, grade = calculate(marks)
    with closing(connect()) as con:
        cursor = con.execute(
            "INSERT INTO students (name, total, percentage, grade) VALUES (?, ?, ?, ?)",
            (name.strip(), total, percentage, grade),
        )
        con.commit()
        student_id = cursor.lastrowid
    return {
        "id": student_id,
        "name": name.strip(),
        "total": total,
        "percentage": percentage,
        "grade": grade,
    }


def delete_student(student_id):
    with closing(connect()) as con:
        cursor = con.execute("DELETE FROM students WHERE id = ?", (student_id,))
        con.commit()
    return cursor.rowcount > 0


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, data=None):
        body = b"" if data is None else json.dumps(data).encode()
        self.send_response(status)
        if data is not None:
            self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if body:
            self.wfile.write(body)

    def do_GET(self):
        match = ROUTES.match(self.path)
        if not match:
            return self._send(404, {"error": "not found"})
        student_id = match.group(1)
        if student_id is None:
            return self._send(200, list_students())
        student = get_student(int(student_id))
        if student is None:
            return self._send(404, {"error": "student not found"})
        self._send(200, student)

    def do_POST(self):
        match = ROUTES.match(self.path)
        if not match or match.group(1) is not None:
            return self._send(404, {"error": "not found"})
        length = int(self.headers.get("Content-Length", 0))
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
            if not isinstance(payload, dict):
                raise ValueError("body must be a JSON object")
            student = add_student(payload)
        except (ValueError, json.JSONDecodeError) as exc:
            return self._send(400, {"error": str(exc)})
        self._send(201, student)

    def do_DELETE(self):
        match = ROUTES.match(self.path)
        if not match or match.group(1) is None:
            return self._send(404, {"error": "not found"})
        if delete_student(int(match.group(1))):
            return self._send(204)
        self._send(404, {"error": "student not found"})

    def log_message(self, format, *args):
        print("%s - %s" % (self.address_string(), format % args))


def main():
    create_database()
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Student Result API on http://127.0.0.1:8000/students")
    server.serve_forever()


if __name__ == "__main__":
    main()
