# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P2 - Custom Module: student_utils
# Date     : November 28, 2026
# ============================================================
# module to, dito nakalagay yung mga reusable na functions para sa grades

PASSING_AVERAGE = 75


# kung walang laman yung list, 0 na lang para di mag-error
def calculate_average(grades):
    if not grades:
        return 0
    return sum(grades) / len(grades)


def is_passing(average, passing=PASSING_AVERAGE):
    return "PASSED" if average >= passing else "FAILED"


def get_highest(grades):
    return max(grades)


def get_lowest(grades):
    return min(grades)


# tatakbo lang to pag ni-run mismo yung file (python student_utils.py),
# hindi pag in-import ng p2_main.py
if __name__ == "__main__":
    sample = [80, 92, 74, 88]
    print("Testing student_utils with", sample)
    print("Average:", calculate_average(sample))
    print("Status :", is_passing(calculate_average(sample)))
    print("Highest:", get_highest(sample))
    print("Lowest :", get_lowest(sample))
