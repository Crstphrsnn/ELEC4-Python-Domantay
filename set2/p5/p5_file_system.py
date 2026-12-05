# Full name: Cristopherson T. Domantay
# Section: IV-BSIT-C

import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.txt")


def load_students():
    try:
        with open(DATA_FILE, encoding="utf-8") as source:
            return [json.loads(line) for line in source if line.strip()]
    except FileNotFoundError:
        return []


def save_students(students):
    # Write to a temporary file before replacing the current records.
    temporary_file = DATA_FILE.with_suffix(".tmp")
    with open(temporary_file, "w", encoding="utf-8") as destination:
        for student in students:
            destination.write(json.dumps(student, ensure_ascii=False) + "\n")
    temporary_file.replace(DATA_FILE)


def find_index(students, student_id):
    return next(
        (index for index, student in enumerate(students) if student["id"] == student_id),
        None,
    )


def read_student(student_id):
    name = input("Full name: ").strip()
    section = input("Course and section: ").strip()
    if not name or not section:
        raise ValueError("Name and course/section are required.")
    try:
        average = float(input("General average: "))
    except ValueError:
        raise ValueError("The average must be a number.") from None
    if not 0 <= average <= 100:
        raise ValueError("The average must be between 0 and 100.")
    return {"id": student_id, "name": name, "section": section, "average": average}


def display_student(student):
    print("{id} | {name} | {section} | {average:.2f}".format(**student))


def main():
    try:
        students = load_students()
    except (OSError, ValueError) as error:
        print(f"Unable to load student records: {error}")
        return
    print(f"Loaded {len(students)} student records.")

    while True:
        print("\n1. Add\n2. Display all\n3. Search by ID\n4. Update\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "5":
            return
        if choice == "2":
            if not students:
                print("There are no student records.")
            for student in students:
                display_student(student)
            continue
        if choice not in {"1", "3", "4"}:
            print("Choose a number from 1 to 5.")
            continue

        student_id = input("Student ID: ").strip()
        if not student_id:
            print("Enter a student ID.")
            continue
        index = find_index(students, student_id)
        if choice == "1" and index is not None:
            print("That student ID already exists.")
            continue
        if choice != "1" and index is None:
            print("Student not found.")
            continue
        if choice == "3":
            display_student(students[index])
            continue

        try:
            updated = students.copy()
            record = read_student(student_id)
            if choice == "1":
                updated.append(record)
            else:
                updated[index] = record
            save_students(updated)
        except (OSError, ValueError) as error:
            print(f"Could not save the record: {error}")
        else:
            students = updated
            print(f"Saved {student_id}.")


if __name__ == "__main__":
    main()
