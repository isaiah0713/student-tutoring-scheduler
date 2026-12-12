# Student Tutoring Scheduler

A web application that helps students find tutors, request tutoring sessions, and manage appointments. The project uses Flask, SQLite, and the Open-Meteo weather API.

## Status
Initial capstone implementation is being developed on a feature branch. See `docs/` for the proposal, design, plans, and guides.

## Run locally
1. Install Python 3.10+.
2. Run `pip install -r requirements.txt`.
3. Run `python seed.py` to create and populate the database.
4. Run `python app.py` and open http://127.0.0.1:5000.

## Technologies
Python, Flask, SQLite, HTML, CSS, JavaScript, Open-Meteo Geocoding and Forecast APIs.

## Database
Eight normalized tables: users, subjects, tutor_profiles, student_profiles, availability, appointments, appointment_notes, and reviews. See `docs/ER_DIAGRAM.md`, `database/schema.sql`, and `database/queries.sql`.

## API integration
The app checks a selected session location's forecast using Open-Meteo so students and tutors can make informed decisions about outdoor or travel-dependent sessions. No API key is required.

## Team workflow
Use Issues for tasks, milestones for project phases, feature branches for changes, pull requests for review, and code reviews before merging. Do not share code by email.

## Academic note
Review and personalize the proposal, meeting notes, sprint plans, reflection, and team contribution records with your actual group's work before submission. Do not claim meetings, reviews, or contributions that did not happen.
