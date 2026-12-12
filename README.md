# Student Result Calculator

A student result calculator in Python and SQLite: a command-line program
and a REST API over the same database.

## What it does

1. Asks for a student name and marks for 5 subjects (each 0 to 100).
2. Calculates the total, percentage, and grade (A/B/C/D/F using simple if-elif conditions).
3. Saves the result in a SQLite database (`students.db`, created automatically).
4. Prints all saved students in descending order of percentage.

## How to run

```bash
python student_result.py
```

## Concepts used

- Python: variables, list, `sum()`, functions, `if-elif-else`, `while` loop for validation, `input()` / `print()`
- SQL basics: `CREATE TABLE`, `INSERT`, `SELECT ... ORDER BY`
- SQLite through Python's built-in `sqlite3` module

## Files

| File | Purpose |
| --- | --- |
| `student_result.py` | The program |
| `schema.sql` | Table creation and sample SQL queries |

## API (api.py)

A small REST API over the same SQLite database, Python standard library only
(http.server + sqlite3):

```bash
python api.py    # http://127.0.0.1:8000/students
```

| Method | Path | Body | Returns |
| --- | --- | --- | --- |
| GET | /students | - | all students, highest percentage first |
| GET | /students/<id> | - | one student, or 404 |
| POST | /students | {"name": "Asha", "marks": [80, 85, 90, 75, 70]} | 201 with total, percentage, grade |
| DELETE | /students/<id> | - | 204, or 404 |

Validation: name is required, marks must be 5 integers between 0 and 100.

## Tests

Six unittest cases against a real HTTP server and a temporary database:

```bash
python -m unittest test_api -v
```

Covers 201 with server-computed total/percentage/grade, 400 on bad input,
204 then 404 on delete, and persistence across requests.

## Limits

- One local SQLite database file; no login or roles.
- Grade rules are fixed in code (90/75/60/40 cutoffs).

## Author

Manideep Daram (B.Tech CSE 2024, Fresher)  
Portfolio: https://0535manideep.github.io/manideepdaram/  
GitHub: https://github.com/0535MANIDEEP  
LinkedIn: https://www.linkedin.com/in/manideep-daram/
