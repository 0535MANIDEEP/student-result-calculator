"""Tests for api.py, against a real HTTP server and a temporary database.

Run:  python -m unittest test_api -v
"""

import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import api
from student_result import create_database


class ApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        api.DATABASE = str(Path(cls.tmp.name) / "test.db")
        create_database_for_test()
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), api.Handler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.tmp.cleanup()

    def request(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(self.base + path, data=data, method=method)
        if data:
            req.add_header("Content-Type", "application/json")
        try:
            with urllib.request.urlopen(req) as res:
                raw = res.read()
                return res.status, json.loads(raw) if raw else None
        except urllib.error.HTTPError as err:
            raw = err.read()
            return err.code, json.loads(raw) if raw else None

    def test_01_empty_list(self):
        status, data = self.request("GET", "/students")
        self.assertEqual(status, 200)
        self.assertEqual(data, [])

    def test_02_create_student(self):
        status, data = self.request("POST", "/students", {"name": "Asha", "marks": [80, 85, 90, 75, 70]})
        self.assertEqual(status, 201)
        self.assertEqual(data["name"], "Asha")
        self.assertEqual(data["total"], 400)
        self.assertEqual(data["percentage"], 80.0)
        self.assertEqual(data["grade"], "B")

    def test_03_get_and_list(self):
        status, data = self.request("GET", "/students")
        self.assertEqual(status, 200)
        self.assertEqual(len(data), 1)
        student_id = data[0]["id"]
        status, one = self.request("GET", f"/students/{student_id}")
        self.assertEqual(status, 200)
        self.assertEqual(one["name"], "Asha")

    def test_04_validation(self):
        status, _ = self.request("POST", "/students", {"name": "", "marks": [1, 2, 3, 4, 5]})
        self.assertEqual(status, 400)
        status, _ = self.request("POST", "/students", {"name": "Ravi", "marks": [1, 2, 3]})
        self.assertEqual(status, 400)
        status, _ = self.request("POST", "/students", {"name": "Ravi", "marks": [1, 2, 3, 4, 101]})
        self.assertEqual(status, 400)

    def test_05_not_found(self):
        self.assertEqual(self.request("GET", "/students/9999")[0], 404)
        self.assertEqual(self.request("GET", "/nope")[0], 404)

    def test_06_delete(self):
        _, data = self.request("GET", "/students")
        student_id = data[0]["id"]
        self.assertEqual(self.request("DELETE", f"/students/{student_id}")[0], 204)
        self.assertEqual(self.request("GET", f"/students/{student_id}")[0], 404)


def create_database_for_test():
    import sqlite3
    from contextlib import closing

    with closing(sqlite3.connect(api.DATABASE)) as con:
        con.execute(
            """CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT, total INTEGER, percentage REAL, grade TEXT)"""
        )
        con.commit()


if __name__ == "__main__":
    unittest.main()
