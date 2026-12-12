# ER Diagram

```mermaid
erDiagram
 USERS ||--o| TUTOR_PROFILES : has
 USERS ||--o| STUDENT_PROFILES : has
 TUTOR_PROFILES ||--o{ AVAILABILITY : offers
 STUDENT_PROFILES ||--o{ APPOINTMENTS : requests
 TUTOR_PROFILES ||--o{ APPOINTMENTS : teaches
 SUBJECTS ||--o{ APPOINTMENTS : categorizes
 APPOINTMENTS ||--o{ APPOINTMENT_NOTES : contains
 USERS ||--o{ APPOINTMENT_NOTES : writes
 APPOINTMENTS ||--o| REVIEWS : receives
 USERS { int user_id PK string email UK string role }
 TUTOR_PROFILES { int tutor_id PK_FK decimal hourly_rate }
 STUDENT_PROFILES { int student_id PK_FK string grade_level }
 SUBJECTS { int subject_id PK string subject_name UK }
 AVAILABILITY { int availability_id PK int tutor_id FK }
 APPOINTMENTS { int appointment_id PK int student_id FK int tutor_id FK int subject_id FK int availability_id FK }
 APPOINTMENT_NOTES { int note_id PK int appointment_id FK int author_user_id FK }
 REVIEWS { int review_id PK int appointment_id FK }
```

## Normalization
1NF: atomic values and primary keys. 2NF: non-key attributes depend on the whole key; profile details are separated from users. 3NF: subject names are stored once in subjects; user identity is stored once in users; appointment data references these entities rather than repeating descriptive attributes. Reviews reference the appointment only, so student and tutor are derived through the appointment rather than redundantly stored. Foreign keys preserve relationships.
