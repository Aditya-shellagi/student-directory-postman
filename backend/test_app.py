import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import db
from app import app


class StudentApiTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        db_path_patcher = patch.object(
            db, "DB_PATH", str(Path(self.temp_dir.name) / "students.db")
        )
        db_path_patcher.start()
        self.addCleanup(db_path_patcher.stop)

        config_patcher = patch.dict(app.config, {"TESTING": True})
        config_patcher.start()
        self.addCleanup(config_patcher.stop)

        db.init_db()
        self.client = app.test_client()

    def test_list_students_filters_by_query_branch(self):
        response = self.client.get("/api/students?branch=CSE")

        self.assertEqual(response.status_code, 200)
        students = response.get_json()["data"]
        self.assertEqual(len(students), 2)
        self.assertEqual({student["branch"] for student in students}, {"CSE"})

    def test_create_student_with_duplicate_usn_returns_conflict(self):
        response = self.client.post(
            "/api/students",
            json={
                "name": "Duplicate USN",
                "usn": "4SF23CS001",
                "branch": "CSE",
                "semester": 3,
            },
        )

        self.assertEqual(response.status_code, 409)
        self.assertEqual(
            response.get_json(),
            {"data": None, "error": "USN already exists"},
        )

    def test_update_student_with_duplicate_usn_returns_conflict(self):
        response = self.client.put(
            "/api/students/2",
            json={"usn": "4SF23CS001"},
        )

        self.assertEqual(response.status_code, 409)
        self.assertEqual(
            response.get_json(),
            {"data": None, "error": "USN already exists"},
        )
        student = self.client.get("/api/students/2").get_json()["data"]
        self.assertEqual(student["usn"], "4SF23CS002")


if __name__ == "__main__":
    unittest.main()
