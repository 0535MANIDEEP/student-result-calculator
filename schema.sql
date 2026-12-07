-- Basic SQL practice for the Student Result Calculator.
-- One table, two sample rows, one simple SELECT query.

CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    total INTEGER,
    percentage REAL,
    grade TEXT
);

INSERT INTO students (name, total, percentage, grade) VALUES
    ('Asha', 400, 80.0, 'B'),
    ('Ravi', 325, 65.0, 'C');

-- Show all students, highest percentage first.
SELECT name, total, percentage, grade
FROM students
ORDER BY percentage DESC;
