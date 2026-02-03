"""seed.py — Create and populate SQLite database with Faker data.

Creates:
- ~3 groups
- 3–5 teachers
- 5–8 subjects (each assigned to a teacher)
- 30–50 students (each assigned to a group)
- up to 20 grades per student across all subjects, with random dates

Run:
    python seed.py

Output DB:
    university.db
"""

from __future__ import annotations

import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

from faker import Faker


DB_PATH = Path(__file__).with_name("university.db")
SCHEMA_PATH = Path(__file__).with_name("schema.sql")

GROUPS_N = 3
TEACHERS_RANGE = (3, 5)
SUBJECTS_RANGE = (5, 8)
STUDENTS_RANGE = (30, 50)
MAX_GRADES_PER_STUDENT = 20

GRADE_MIN = 1
GRADE_MAX = 12
DAYS_BACK = 365  # random date within last year


def run_schema(conn: sqlite3.Connection) -> None:
    with SCHEMA_PATH.open("r", encoding="utf-8") as f:
        conn.executescript(f.read())


def seed_data(conn: sqlite3.Connection) -> None:
    faker = Faker("uk_UA")
    cur = conn.cursor()

    # Groups
    group_names = [f"Group-{i+1}" for i in range(GROUPS_N)]
    cur.executemany("INSERT INTO groups(name) VALUES (?)", [(g,) for g in group_names])

    # Teachers
    teachers_n = random.randint(*TEACHERS_RANGE)
    teachers = [(faker.name(),) for _ in range(teachers_n)]
    cur.executemany("INSERT INTO teachers(full_name) VALUES (?)", teachers)
    teacher_ids = [row[0] for row in cur.execute("SELECT id FROM teachers").fetchall()]

    # Subjects
    subjects_n = random.randint(*SUBJECTS_RANGE)
    subject_titles = [
        "Mathematics", "Physics", "History", "Programming", "Databases",
        "English", "Algorithms", "Statistics", "Networks", "Economics"
    ]
    random.shuffle(subject_titles)
    subject_titles = subject_titles[:subjects_n]

    subjects = [(title, random.choice(teacher_ids)) for title in subject_titles]
    cur.executemany("INSERT INTO subjects(name, teacher_id) VALUES (?, ?)", subjects)
    subject_ids = [row[0] for row in cur.execute("SELECT id FROM subjects").fetchall()]

    # Students
    students_n = random.randint(*STUDENTS_RANGE)
    group_ids = [row[0] for row in cur.execute("SELECT id FROM groups").fetchall()]
    students = [(faker.name(), random.choice(group_ids)) for _ in range(students_n)]
    cur.executemany("INSERT INTO students(full_name, group_id) VALUES (?, ?)", students)
    student_ids = [row[0] for row in cur.execute("SELECT id FROM students").fetchall()]

    # Grades
    grades_rows = []
    for sid in student_ids:
        grades_n = random.randint(1, MAX_GRADES_PER_STUDENT)
        for _ in range(grades_n):
            subid = random.choice(subject_ids)
            grade = random.randint(GRADE_MIN, GRADE_MAX)
            d = date.today() - timedelta(days=random.randint(0, DAYS_BACK))
            grades_rows.append((sid, subid, grade, d.isoformat()))

    cur.executemany(
        "INSERT INTO grades(student_id, subject_id, grade, grade_date) VALUES (?, ?, ?, ?)",
        grades_rows,
    )

    conn.commit()


def main() -> None:
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH.as_posix())
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
        run_schema(conn)
        seed_data(conn)
        print(f"OK: created and seeded {DB_PATH}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
