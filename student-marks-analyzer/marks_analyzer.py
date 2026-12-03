"""Analyze student marks from a CSV file."""

import csv
from pathlib import Path

CSV_FILE = Path(__file__).with_name("students.csv")

def grade_for(marks):
    if marks >= 90:
        return "A"
    if marks >= 80:
        return "B"
    if marks >= 70:
        return "C"
    if marks >= 60:
        return "D"
    return "F"

def load_students(file_path):
    students = []
    with file_path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {"student_id", "name", "marks"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV needs student_id, name, and marks columns.")
        for line, row in enumerate(reader, start=2):
            try:
                marks = float(row["marks"])
            except (TypeError, ValueError):
                print(f"Skipping row {line}: marks must be numeric.")
                continue
            if not 0 <= marks <= 100 or not row["name"].strip():
                print(f"Skipping row {line}: invalid name or marks.")
                continue
            students.append({
                "student_id": row["student_id"].strip(),
                "name": row["name"].strip(),
                "marks": marks,
            })
    return students

def main():
    try:
        students = load_students(CSV_FILE)
    except (OSError, ValueError) as error:
        print("Could not read student data:", error)
        return
    if not students:
        print("No valid student records found.")
        return
    print("STUDENT RESULTS")
    for student in sorted(students, key=lambda s: s["marks"], reverse=True):
        print(f'{student["student_id"]}  {student["name"]:<12} '
              f'{student["marks"]:>5.1f}  Grade: {grade_for(student["marks"])}')
    average = sum(s["marks"] for s in students) / len(students)
    top = max(students, key=lambda s: s["marks"])
    print(f"Class average: {average:.2f}")
    print(f'Top scorer: {top["name"]} ({top["marks"]:.1f})')

if __name__ == "__main__":
    main()
