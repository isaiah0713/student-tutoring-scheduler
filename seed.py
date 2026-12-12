import sqlite3
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DB=ROOT/"tutoring.db"
with sqlite3.connect(DB) as conn:
    conn.execute("PRAGMA foreign_keys=ON")
    conn.executescript((ROOT/"database/schema.sql").read_text(encoding="utf-8"))
    conn.executescript((ROOT/"database/seed.sql").read_text(encoding="utf-8"))
print("Database created and sample data loaded.")
