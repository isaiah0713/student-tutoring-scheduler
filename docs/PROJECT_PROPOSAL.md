# Project Proposal: Student Tutoring Scheduler

## Problem
Students can have difficulty finding academic help and coordinating a session that works for both student and tutor. Informal messages and spreadsheets can lead to missed details and scheduling confusion.

## Solution
A web application that stores tutor and student profiles, subjects, availability, appointment requests, session notes, and reviews in a relational database. Users can search tutor information, manage appointments, and check local weather when deciding whether an in-person session is practical.

## Intended users
College students seeking academic support and tutors offering sessions.

## Scope and success criteria
The capstone demonstrates an eight-table 3NF relational database, SQL operations and reports, a Flask interface, validation, appointment CRUD, search, sorting, and Open-Meteo API integration. All tables have keys; sample data supports joins and aggregates; the app creates, views, updates, and deletes appointments; weather lookup returns forecast information.

## Assumptions and limits
This educational prototype uses SQLite and does not implement production authentication, payment processing, or private student-data protections. Use fictional sample records only.
