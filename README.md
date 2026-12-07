# Student Result Calculator

A simple college-level practice project using Python basics and SQL basics.

## What it does

1. Asks for a student name and marks for 5 subjects (each 0 to 100).
2. Calculates the total, percentage, and grade (A/B/C/D/F using simple if-elif conditions).
3. Saves the result in a SQLite database (`students.db`, created automatically).
4. Prints all saved students in descending order of percentage.

## How to run

```bash
python student_result.py
```

Example input:

```text
Student name: Asha
Marks for subject 1 (0-100): 80
Marks for subject 2 (0-100): 85
Marks for subject 3 (0-100): 90
Marks for subject 4 (0-100): 75
Marks for subject 5 (0-100): 70
Add another student? (y/n): n
```

Output:

```text
Asha: Total=400, Percentage=80.0%, Grade=B
```

## Concepts used

- Python: variables, list, `sum()`, functions, `if-elif-else`, `while` loop for marks validation, `input()` / `print()`
- SQL basics: `CREATE TABLE`, `INSERT`, `SELECT ... ORDER BY`
- SQLite through Python's built-in `sqlite3` module (no database server needed)

## Files

| File | Purpose |
| --- | --- |
| `student_result.py` | The whole program |
| `schema.sql` | Basic SQL practice: table creation, sample rows, one SELECT query |

## Limits

- Command-line only, no GUI or website.
- One database file on the same computer; no login or roles.
- Grade rules are fixed in code (90/75/60/40 cutoffs).
