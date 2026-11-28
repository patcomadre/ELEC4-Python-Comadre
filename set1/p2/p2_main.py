# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P2 - Main program that uses the student_utils module
# Date     : November 28, 2026
# ============================================================

# import style 1: "import module" -> student_utils.function()
import student_utils

# import style 2: "from module import name" -> diretso na yung pangalan
from student_utils import get_highest, get_lowest

# built-in modules
import datetime
import math


# kukuha ng grades hanggang mag-type ng 'done'
def read_grades():
    grades = []
    print("Enter grades one at a time (0-100). Type 'done' when finished.")
    while True:
        entry = input(f"  Grade #{len(grades) + 1}: ").strip().lower()
        if entry == "done":
            if grades:
                return grades
            print("  Please enter at least one grade first.")
            continue
        try:
            grade = float(entry)
            if 0 <= grade <= 100:
                grades.append(grade)
            else:
                print("  Grade must be from 0 to 100.")
        except ValueError:
            print("  Invalid input. Enter a number or 'done'.")


def main():
    print("===== STUDENT REPORT (using student_utils) =====")
    name = input("Student name: ").strip() or "Unnamed Student"
    grades = read_grades()

    # gamit yung "import module" style
    average = student_utils.calculate_average(grades)
    status = student_utils.is_passing(average)

    # gamit yung "from module import name" style
    highest = get_highest(grades)
    lowest = get_lowest(grades)

    # datetime para makita kung kelan ginawa yung report
    generated_on = datetime.datetime.now().strftime("%B %d, %Y %I:%M %p")

    print("\n================ REPORT ================")
    print(f"Prepared by : John Patrick Mararac Comadre")
    print(f"Generated   : {generated_on}")
    print(f"Student     : {name}")
    print(f"Grades      : {', '.join(f'{g:g}' for g in grades)}")
    print(f"Average     : {average:.2f}")
    # math.ceil, ni-round up yung average
    print(f"Rounded up  : {math.ceil(average)}")
    print(f"Highest     : {highest:g}")
    print(f"Lowest      : {lowest:g}")
    print(f"Status      : {status}")
    print("========================================")


if __name__ == "__main__":
    main()
