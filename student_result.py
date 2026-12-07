"""Student Result Calculator - college-level practice project.

Enter a student name and marks for 5 subjects.
The program calculates total, percentage and grade,
saves the result in a SQLite database, and prints all results.

Run:  python student_result.py
"""
import sqlite3

DATABASE = "students.db"


def create_database():
    con = sqlite3.connect(DATABASE)
    con.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            total INTEGER,
            percentage REAL,
            grade TEXT
        )
    """)
    con.commit()
    con.close()


def calculate(marks):
    total = sum(marks)
    percentage = total / 5
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"
    return total, round(percentage, 2), grade


def save_student(name, total, percentage, grade):
    con = sqlite3.connect(DATABASE)
    con.execute(
        "INSERT INTO students (name, total, percentage, grade) VALUES (?, ?, ?, ?)",
        (name, total, percentage, grade),
    )
    con.commit()
    con.close()


def show_all_students():
    con = sqlite3.connect(DATABASE)
    rows = con.execute(
        "SELECT name, total, percentage, grade FROM students ORDER BY percentage DESC"
    ).fetchall()
    con.close()
    print("\n--- All Students (highest percentage first) ---")
    for name, total, percentage, grade in rows:
        print(f"{name}: Total={total}, Percentage={percentage}%, Grade={grade}")


def main():
    create_database()
    while True:
        name = input("Student name: ").strip()
        marks = []
        for subject in range(1, 6):
            while True:
                value = int(input(f"Marks for subject {subject} (0-100): "))
                if 0 <= value <= 100:
                    marks.append(value)
                    break
                print("Please enter marks between 0 and 100.")
        total, percentage, grade = calculate(marks)
        save_student(name, total, percentage, grade)
        print(f"\n{name}: Total={total}, Percentage={percentage}%, Grade={grade}")
        again = input("Add another student? (y/n): ").strip().lower()
        if again != "y":
            break
    show_all_students()


if __name__ == "__main__":
    main()
