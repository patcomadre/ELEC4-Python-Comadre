# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P5 - Student Information File System (File I/O)
# Date     : November 29, 2026
# ============================================================

import os

# students.txt ay katabi ng .py file, kahit saan i-run
FILE_NAME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.txt")
SEPARATOR = "|"  # pang-hiwalay ng fields sa isang linya


# --- file functions ---

# babasahin lahat ng records; kung wala pang file, empty list lang
def load_students():
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(SEPARATOR)
                if len(parts) != 4:
                    continue  # skip kapag sira yung linya
                student_id, name, course, average = parts
                try:
                    students.append({
                        "id": student_id,
                        "name": name,
                        "course": course,
                        "average": float(average),
                    })
                except ValueError:
                    continue  # skip kapag hindi number yung average
    except FileNotFoundError:
        print("(No students.txt yet - starting with an empty list.)")
    return students


# isusulat ulit lahat (write mode) - gamit pag may na-update
def save_all(students):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for s in students:
            file.write(to_line(s))


# isang record lang idadagdag sa dulo (append mode)
def append_student(student):
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(to_line(student))


def to_line(student):
    return SEPARATOR.join([
        student["id"], student["name"], student["course"], f"{student['average']:.2f}"
    ]) + "\n"


# --- input helpers ---

def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if not value:
            print("  This field cannot be empty.")
        elif SEPARATOR in value:
            print(f"  Please do not use the '{SEPARATOR}' character.")
        else:
            return value


# exception handling pag letters yung tinype sa average
def ask_average(prompt):
    while True:
        try:
            average = float(input(prompt))
        except ValueError:
            print("  Invalid input. Please enter a NUMBER for the average.")
            continue
        if 0 <= average <= 100:
            return average
        print("  Average must be from 0 to 100.")


def find_student(students, student_id):
    for s in students:
        if s["id"].lower() == student_id.lower():
            return s
    return None


# --- menu actions ---

def add_student(students):
    student_id = ask_text("Student ID: ")
    if find_student(students, student_id):
        print(f"Student ID '{student_id}' already exists.")
        return
    student = {
        "id": student_id,
        "name": ask_text("Full name: "),
        "course": ask_text("Course/Section: "),
        "average": ask_average("General average: "),
    }
    students.append(student)
    append_student(student)
    print("Student saved to students.txt!")


def display_all(students):
    if not students:
        print("No student records yet.")
        return
    print(f"\n{'ID':<12}{'Full Name':<28}{'Course/Section':<18}{'Average':>8}")
    print("-" * 66)
    for s in students:
        print(f"{s['id']:<12}{s['name']:<28}{s['course']:<18}{s['average']:>8.2f}")
    print(f"Total records: {len(students)}")


def show_one(student):
    print(f"  ID             : {student['id']}")
    print(f"  Full name      : {student['name']}")
    print(f"  Course/Section : {student['course']}")
    print(f"  General average: {student['average']:.2f}")


def search_by_id(students):
    student = find_student(students, ask_text("Enter student ID to search: "))
    if student:
        print("Student found:")
        show_one(student)
    else:
        print("No student with that ID.")


# Enter lang kapag ayaw palitan yung field
def update_student(students):
    student = find_student(students, ask_text("Enter student ID to update: "))
    if not student:
        print("No student with that ID.")
        return
    print("Current record:")
    show_one(student)
    print("Press Enter to keep the current value.")

    new_name = input(f"New full name [{student['name']}]: ").strip()
    new_course = input(f"New course/section [{student['course']}]: ").strip()
    if new_name and SEPARATOR not in new_name:
        student["name"] = new_name
    if new_course and SEPARATOR not in new_course:
        student["course"] = new_course

    while True:
        new_average = input(f"New average [{student['average']:.2f}]: ").strip()
        if not new_average:
            break
        try:
            value = float(new_average)
            if 0 <= value <= 100:
                student["average"] = value
                break
            print("  Average must be from 0 to 100.")
        except ValueError:
            print("  Invalid input. Please enter a NUMBER.")

    save_all(students)
    print("Record updated and saved!")


def show_menu():
    print("\n===== STUDENT INFORMATION FILE SYSTEM =====")
    print("Programmed by: John Patrick Mararac Comadre")
    print("[1] Add student")
    print("[2] Display all students")
    print("[3] Search by ID")
    print("[4] Update student")
    print("[5] Exit")


def main():
    students = load_students()
    print(f"Loaded {len(students)} record(s) from students.txt")

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_by_id(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Goodbye! Your records are saved in students.txt")
            break
        else:
            print("Invalid choice. Please pick 1 to 5.")


if __name__ == "__main__":
    main()
