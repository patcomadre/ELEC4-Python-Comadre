# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P1 - Student Grade Calculator (Functions)
# Date     : November 28, 2026
# ============================================================

# global variables, pwede basahin ng kahit anong function
PASSING_AVERAGE = 75
MIN_GRADE = 0
MAX_GRADE = 100


# paulit-ulit magtatanong hanggang tama yung grade (0-100 lang)
def get_valid_grade(prompt):
    while True:
        user_input = input(prompt).strip()
        try:
            grade = float(user_input)
        except ValueError:
            print("  Invalid input. Please enter a NUMBER.")
            continue

        if MIN_GRADE <= grade <= MAX_GRADE:
            return grade
        print(f"  Grade must be from {MIN_GRADE} to {MAX_GRADE}. Try again.")


# tatanungin muna kung ilang grades, tapos isa-isang kukunin
def accept_grades():
    while True:
        try:
            count = int(input("How many grades will you enter? "))
            if count > 0:
                break
            print("  Please enter at least 1.")
        except ValueError:
            print("  Invalid input. Please enter a whole number.")

    grades = []  # local lang to, dito lang sa function nag-eexist
    for number in range(1, count + 1):
        grades.append(get_valid_grade(f"  Enter grade #{number}: "))
    return grades


# --- computing functions: tumatanggap ng grades, nagre-return, walang print ---

def compute_average(grades):
    return sum(grades) / len(grades)


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


# default argument yung passing, 75 kung walang binigay
def get_status(average, passing=PASSING_AVERAGE):
    return "PASSED" if average >= passing else "FAILED"


# --- display ---

# dito lang nagpi-print, gamit yung mga nireturn ng computing functions
def show_results(student_name, grades):
    average = compute_average(grades)
    print("\n========== GRADE REPORT ==========")
    print(f"Student : {student_name}")
    print(f"Grades  : {', '.join(f'{g:g}' for g in grades)}")
    print(f"Average : {average:.2f}")
    print(f"Highest : {get_highest(grades):g}")
    print(f"Lowest  : {get_lowest(grades):g}")
    print(f"Status  : {get_status(average)}")
    print("==================================")


def show_menu():
    print("\n===== STUDENT GRADE CALCULATOR =====")
    print("Programmed by: John Patrick Mararac Comadre")
    print("[1] Enter grades")
    print("[2] View results")
    print("[3] Exit")


def main():
    student_name = ""
    grades = []  # local sa main, ipapasa as argument sa ibang functions

    # tuloy-tuloy yung menu hanggang piliin yung exit
    while True:
        show_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            student_name = input("Student name: ").strip() or "Unnamed Student"
            grades = accept_grades()
            print("Grades saved!")
        elif choice == "2":
            if not grades:
                print("No grades yet. Please choose [1] first.")
            else:
                show_results(student_name, grades)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1, 2, or 3.")


if __name__ == "__main__":
    main()


# ------------------------------------------------------------
# LOCAL vs GLOBAL VARIABLE
# Yung global variable ay nasa labas ng function, tulad ng PASSING_AVERAGE sa
# taas, kaya nababasa siya ng kahit anong function gaya ng get_status().
# Yung local variable naman ay ginawa sa loob ng function at doon lang siya
# nagagamit, tulad ng "grades" list sa loob ng accept_grades() at "average"
# sa show_results(). Kasi local yung "grades" sa main(), pinapasa ko siya as
# argument sa compute_average(), get_highest(), at get_lowest() imbes na gawing
# global, para hiwa-hiwalay at mas malinis yung bawat function.
# ------------------------------------------------------------
