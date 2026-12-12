-- READ: active tutors
SELECT u.user_id,u.first_name,u.last_name,u.email,tp.hourly_rate,tp.location
FROM users u JOIN tutor_profiles tp ON tp.tutor_id=u.user_id
WHERE tp.is_active=1 ORDER BY u.last_name,u.first_name;

-- Multi-table JOIN: appointment roster
SELECT a.appointment_id,a.scheduled_at,a.status,
       s.first_name||' '||s.last_name AS student,
       t.first_name||' '||t.last_name AS tutor,sub.subject_name
FROM appointments a
JOIN users s ON s.user_id=a.student_id
JOIN users t ON t.user_id=a.tutor_id
JOIN subjects sub ON sub.subject_id=a.subject_id
ORDER BY a.scheduled_at;

-- Aggregate: review count and average rating by tutor
SELECT u.first_name,u.last_name,COUNT(r.review_id) AS review_count,
       ROUND(AVG(r.rating),2) AS average_rating
FROM tutor_profiles tp JOIN users u ON u.user_id=tp.tutor_id
LEFT JOIN appointments a ON a.tutor_id=tp.tutor_id
LEFT JOIN reviews r ON r.appointment_id=a.appointment_id
GROUP BY tp.tutor_id,u.first_name,u.last_name;

-- CREATE example: add the parent user before its student profile
INSERT INTO users(user_id,first_name,last_name,email,role)
VALUES (99,'Sample','Student','sample.student@example.com','student');
INSERT INTO student_profiles(student_id,grade_level,learning_goals)
VALUES (99,'College','Sample goal');
-- UPDATE example
UPDATE appointments SET status='confirmed' WHERE appointment_id=1;
-- DELETE example (test data only)
DELETE FROM appointment_notes WHERE note_id=99;
