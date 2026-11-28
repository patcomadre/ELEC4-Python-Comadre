# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P3 - Student Record Manager (Lists and Sets)
# Date     : November 28, 2026
# ============================================================

students = []         # list - dito yung mga pangalan kung paano tinype (pang-display)
student_keys = set()  # set - lowercase na pangalan, pang-check ng duplicate


# tinatanggal extra spaces tapos lowercase, para pareho lang
# yung "Juan Cruz", "juan cruz", at "  JUAN   CRUZ "
def normalize(name):
    return " ".join(name.split()).lower()


def add_student(name):
    clean_name = " ".join(name.split())
    if not clean_name:
        print("Name cannot be empty.")
        return
    key = normalize(clean_name)
    # check muna sa set kung meron na
    if key in student_keys:
        print(f"'{clean_name}' already exists. Duplicate not added.")
        return
    students.append(clean_name)
    student_keys.add(key)
    print(f"'{clean_name}' was added.")


def remove_student(name):
    key = normalize(name)
    if key not in student_keys:
        print(f"'{name.strip()}' was not found.")
        return
    # hanapin sa list yung katugma (kahit iba capitalization) tapos tanggalin
    for existing in students:
        if normalize(existing) == key:
            students.remove(existing)
            student_keys.discard(key)
            print(f"'{existing}' was removed.")
            return


# partial search, kahit "cruz" lang makikita si Juan Cruz
def search_students(keyword):
    keyword = normalize(keyword)
    return [name for name in students if keyword in name.lower()]


# naka-alphabetical, may number, tapos total sa dulo
def display_students():
    if not students:
        print("No students recorded yet.")
        return
    print("\n----- STUDENT LIST -----")
    for number, name in enumerate(sorted(students, key=str.lower), start=1):
        print(f"{number}. {name}")
    print(f"Total students: {len(students)}")


def show_menu():
    print("\n===== STUDENT RECORD MANAGER =====")
    print("Programmed by: John Patrick Mararac Comadre")
    print("[1] Add student")
    print("[2] Remove student")
    print("[3] Search student")
    print("[4] Display all students")
    print("[5] Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student(input("Enter student name to add: "))
        elif choice == "2":
            remove_student(input("Enter student name to remove: "))
        elif choice == "3":
            keyword = input("Enter name (or part of name) to search: ")
            if not keyword.strip():
                print("Please type something to search.")
                continue
            results = search_students(keyword)
            if results:
                print(f"Found {len(results)} match(es):")
                for name in sorted(results, key=str.lower):
                    print(f"  - {name}")
            else:
                print("No matching student found.")
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1 to 5.")


if __name__ == "__main__":
    main()


# ------------------------------------------------------------
# LIST vs SET
# Yung list ay may order, pwede may duplicate, at nakaayos kung paano mo
# nilagay yung items, kaya ginamit ko yung "students" list para i-store yung
# mga pangalan as is at para ma-sort at ma-number pag dinisplay. Yung set naman
# ay walang order at hindi pwede may duplicate, tapos mabilis mag-check kung
# andun na yung isang item. Ginamit ko yung "student_keys" set para i-store
# yung lowercase na pangalan, kaya bago mag-add chine-check ko muna kung nasa
# set na para di madoble yung "Juan Cruz" at "juan cruz".
# ------------------------------------------------------------
