# Student Result Calculator

A simple command-line practice project using Python and SQLite.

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

## Limits

- Command-line only.
- One local SQLite database file; no login or roles.
- Grade rules are fixed in code (90/75/60/40 cutoffs).

## Author

Manideep Daram (B.Tech CSE 2024, Fresher)  
Portfolio: https://0535manideep.github.io/manideepdaram/  
GitHub: https://github.com/0535MANIDEEP  
LinkedIn: https://www.linkedin.com/in/manideep-daram/

## Related

- Weather App (React): https://github.com/0535MANIDEEP/weather-app-react (live: https://0535manideep.github.io/weather-app-react/)
