import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import requests

BASE = Path(__file__).resolve().parent
DB = BASE / "tutoring.db"
app = Flask(__name__)
app.secret_key = "development-only-change-before-deployment"

def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db

@app.get("/")
def index():
    q = request.args.get("q", "").strip()
    sort = request.args.get("sort", "scheduled_at")
    if sort not in {"scheduled_at", "status", "subject_name"}:
        sort = "scheduled_at"
    sort_column = {"scheduled_at": "a.scheduled_at", "status": "a.status", "subject_name": "sub.subject_name"}[sort]
    with connect() as db:
        tutors = db.execute("""SELECT u.user_id,u.first_name,u.last_name,u.email,t.hourly_rate,t.location,t.bio
            FROM tutor_profiles t JOIN users u ON u.user_id=t.tutor_id
            WHERE t.is_active=1 AND (u.first_name LIKE ? OR u.last_name LIKE ? OR t.bio LIKE ?)
            ORDER BY u.last_name""", (f"%{q}%", f"%{q}%", f"%{q}%")).fetchall()
        appointments = db.execute(f"""SELECT a.*,s.first_name||' '||s.last_name student_name,
            t.first_name||' '||t.last_name tutor_name,sub.subject_name
            FROM appointments a JOIN users s ON s.user_id=a.student_id
            JOIN users t ON t.user_id=a.tutor_id JOIN subjects sub ON sub.subject_id=a.subject_id
            WHERE (?='' OR s.first_name LIKE ? OR t.first_name LIKE ? OR sub.subject_name LIKE ?)
            ORDER BY {sort_column}""", (q,f"%{q}%",f"%{q}%",f"%{q}%")).fetchall()
        students = db.execute("SELECT u.user_id,u.first_name,u.last_name FROM student_profiles p JOIN users u ON u.user_id=p.student_id ORDER BY u.last_name").fetchall()
        subjects = db.execute("SELECT * FROM subjects ORDER BY subject_name").fetchall()
    return render_template("index.html", tutors=tutors, appointments=appointments, students=students, subjects=subjects, q=q, sort=sort)

@app.post("/appointments")
def create_appointment():
    try:
        student_id = int(request.form["student_id"])
        tutor_id = int(request.form["tutor_id"])
        subject_id = int(request.form["subject_id"])
        duration = int(request.form["duration_minutes"])
        scheduled = request.form["scheduled_at"].strip()
        location = request.form.get("session_location", "Online").strip() or "Online"
        if not scheduled or duration < 15 or duration > 240:
            raise ValueError("Choose a date/time and duration from 15 to 240 minutes.")
        with connect() as db:
            db.execute("INSERT INTO appointments(student_id,tutor_id,subject_id,scheduled_at,duration_minutes,session_location) VALUES(?,?,?,?,?,?)",
                       (student_id,tutor_id,subject_id,scheduled,duration,location))
        flash("Tutoring appointment created.", "success")
    except (ValueError, KeyError, sqlite3.IntegrityError) as e:
        flash(f"Could not create appointment: {e}", "error")
    return redirect(url_for("index"))

@app.post("/appointments/<int:appointment_id>/status")
def update_status(appointment_id):
    status = request.form.get("status")
    if status not in {"requested", "confirmed", "completed", "cancelled"}:
        flash("Invalid appointment status.", "error")
    else:
        with connect() as db:
            cur = db.execute("UPDATE appointments SET status=? WHERE appointment_id=?", (status,appointment_id))
        flash("Appointment updated." if cur.rowcount else "Appointment not found.", "success" if cur.rowcount else "error")
    return redirect(url_for("index"))

@app.post("/appointments/<int:appointment_id>/delete")
def delete_appointment(appointment_id):
    with connect() as db:
        cur = db.execute("DELETE FROM appointments WHERE appointment_id=?", (appointment_id,))
    flash("Appointment deleted." if cur.rowcount else "Appointment not found.", "success" if cur.rowcount else "error")
    return redirect(url_for("index"))

@app.get("/api/weather")
def weather():
    city = request.args.get("city", "Augusta, Georgia").strip()
    if not city:
        return jsonify(error="Enter a city."), 400
    try:
        geo = requests.get("https://geocoding-api.open-meteo.com/v1/search",
            params={"name":city,"count":1,"language":"en","format":"json"}, timeout=8)
        geo.raise_for_status()
        results = geo.json().get("results", [])
        if not results:
            return jsonify(error="Location not found."), 404
        place = results[0]
        forecast = requests.get("https://api.open-meteo.com/v1/forecast",
            params={"latitude":place["latitude"],"longitude":place["longitude"],
                    "current":"temperature_2m,precipitation,weather_code",
                    "daily":"precipitation_probability_max,temperature_2m_max,temperature_2m_min",
                    "timezone":"auto"}, timeout=8)
        forecast.raise_for_status()
        data = forecast.json()
        return jsonify(location=f'{place["name"]}, {place.get("admin1","")}',
            current=data.get("current",{}), daily=data.get("daily",{}),
            tip="Check rain probability and temperature before choosing an outdoor tutoring location.")
    except requests.RequestException:
        return jsonify(error="Weather service is temporarily unavailable. Please try again."), 502

if __name__ == "__main__":
    if not DB.exists():
        with connect() as db:
            db.executescript((BASE/"database/schema.sql").read_text(encoding="utf-8"))
            db.executescript((BASE/"database/seed.sql").read_text(encoding="utf-8"))
    app.run(debug=True)
