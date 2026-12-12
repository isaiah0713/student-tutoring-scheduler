# Student Tutoring Scheduler

A student support web application for discovering tutors and managing tutoring appointments. Built as an Augusta Tech database capstone using Python, Flask, SQLite, and Open-Meteo.

## Run the application
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Create the database and sample records: `python seed.py`.
5. Start the web app: `python app.py`.
6. Open http://127.0.0.1:5000.

## Features
- Browse and search tutor profiles.
- Create tutoring appointments.
- Read appointment details with student, tutor, and subject joins.
- Update appointment status and delete appointments.
- Sort appointment results by date, status, or subject.
- Validate required fields and appointment duration.
- Check current and daily forecast details for a city using Open-Meteo geocoding and forecast APIs.

## Database
The SQLite schema contains eight related tables: users, subjects, tutor_profiles, student_profiles, availability, appointments, appointment_notes, and reviews. Primary keys, foreign keys, unique constraints, CHECK constraints, and indexes support data integrity. See the ER diagram, schema, sample data, and query examples in the database and docs folders.

## Run automated tests

After installing dependencies, run `python -m unittest discover -s tests -v`. GitHub Actions also runs these tests for pushes to the project branch and pull requests targeting `main`.

## Project documentation
- Proposal: docs/PROJECT_PROPOSAL.md
- ER diagram and normalization: docs/ER_DIAGRAM.md
- Sprint plan: docs/SPRINT_PLAN.md
- Meeting notes template: docs/MEETING_NOTES_TEMPLATE.md
- Wireframes: docs/WIREFRAMES.md
- API documentation: docs/API_DOCUMENTATION.md
- User guide: docs/USER_GUIDE.md
- Developer guide: docs/DEVELOPER_GUIDE.md
- Final reflection template: docs/FINAL_REFLECTION_TEMPLATE.md

## GitHub collaboration
Work on feature branches, create issues for tasks, open pull requests, and review code before merging. The project branch is submitted as a pull request to main. Team members should add their real meeting notes, assignments, review comments, and reflection before submission. No code should be emailed.

## Important academic and security notes
The sample people and emails are fictional. This is a classroom prototype, not a production student-record system. Before deployment, add authentication, authorization, CSRF protection, HTTPS, secure environment-based secrets, and disable Flask debug mode. Complete meeting notes and reflections truthfully with your team's actual work.
