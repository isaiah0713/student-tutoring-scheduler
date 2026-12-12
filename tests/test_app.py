import sqlite3
import tempfile
import unittest
from pathlib import Path

import app as scheduler


ROOT = Path(__file__).resolve().parents[1]


class SchedulerAppTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        scheduler.DB = Path(self.temp_dir.name) / "test_tutoring.db"
        with sqlite3.connect(scheduler.DB) as db:
            db.execute("PRAGMA foreign_keys=ON")
            db.executescript((ROOT / "database" / "schema.sql").read_text(encoding="utf-8"))
            db.executescript((ROOT / "database" / "seed.sql").read_text(encoding="utf-8"))
        scheduler.app.config.update(TESTING=True, SECRET_KEY="test-secret")
        self.client = scheduler.app.test_client()

    def tearDown(self):
        self.temp_dir.cleanup()

    def appointment_count(self):
        with sqlite3.connect(scheduler.DB) as db:
            return db.execute("SELECT COUNT(*) FROM appointments").fetchone()[0]

    def test_home_page_loads_with_seed_data(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Student Tutoring Scheduler", response.data)
        self.assertIn(b"Jordan Lee", response.data)

    def test_search_and_sort_options_load(self):
        response = self.client.get("/?q=Taylor&sort=status")
        self.assertEqual(response.status_code, 200)

    def test_create_appointment(self):
        response = self.client.post("/appointments", data={
            "student_id": "2",
            "tutor_id": "1",
            "subject_id": "1",
            "scheduled_at": "2030-05-22T15:00",
            "duration_minutes": "60",
            "session_location": "Online",
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.appointment_count(), 1)

    def test_invalid_duration_does_not_create_appointment(self):
        response = self.client.post("/appointments", data={
            "student_id": "2",
            "tutor_id": "1",
            "subject_id": "1",
            "scheduled_at": "2030-05-22T15:00",
            "duration_minutes": "10",
            "session_location": "Online",
        })
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.appointment_count(), 0)

    def test_update_and_delete_appointment(self):
        created = self.client.post("/appointments", data={
            "student_id": "2",
            "tutor_id": "1",
            "subject_id": "1",
            "scheduled_at": "2030-05-22T15:00",
            "duration_minutes": "60",
            "session_location": "Online",
        })
        self.assertEqual(created.status_code, 302)
        with sqlite3.connect(scheduler.DB) as db:
            appointment_id = db.execute(
                "SELECT appointment_id FROM appointments"
            ).fetchone()[0]

        updated = self.client.post(
            f"/appointments/{appointment_id}/status",
            data={"status": "confirmed"},
        )
        self.assertEqual(updated.status_code, 302)
        with sqlite3.connect(scheduler.DB) as db:
            status = db.execute(
                "SELECT status FROM appointments WHERE appointment_id=?",
                (appointment_id,),
            ).fetchone()[0]
        self.assertEqual(status, "confirmed")

        deleted = self.client.post(f"/appointments/{appointment_id}/delete")
        self.assertEqual(deleted.status_code, 302)
        self.assertEqual(self.appointment_count(), 0)

    def test_invalid_status_is_rejected(self):
        response = self.client.post(
            "/appointments/1/status", data={"status": "not-a-status"}
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.appointment_count(), 0)

    def test_weather_endpoint_rejects_blank_city(self):
        response = self.client.get("/api/weather?city=")
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
