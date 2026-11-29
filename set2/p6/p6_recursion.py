# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P6 - Recursion Toolkit
# Date     : November 29, 2026
# ============================================================


# FACTORIAL
# Base case     : kapag n ay 0 o 1, ibalik ang 1
# Recursive call: n * factorial(n - 1)
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# FIBONACCI (0, 1, 1, 2, 3, 5, 8, ...)
# Base case     : kapag n ay 0 ibalik 0, kapag n ay 1 ibalik 1
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# FIRST N TERMS (pang-display ng sequence, recursive din, walang loop)
# Nagsisimula sa fibonacci(1) para yung huling term ay ang nth number mismo
# (halimbawa n = 7 -> 1, 1, 2, 3, 5, 8, 13, at 13 ang 7th Fibonacci number)
# Base case     : kapag n ay 0, wala nang term -> empty list
# Recursive call: fibonacci_terms(n - 1) + [fibonacci(n)]
def fibonacci_terms(n):
    if n == 0:
        return []
    return fibonacci_terms(n - 1) + [fibonacci(n)]


# SUM OF NUMBERS 1 to n
# Base case     : kapag n ay 0 o mas mababa, ibalik ang 0
# Recursive call: n + sum_numbers(n - 1)
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# RECURSIVE SEARCH
# Base case     : kapag empty na ang list -> False (wala)
#                 kapag ang unang item ay ang target -> True (nahanap)
# Recursive call: search(items[1:], target) - hanapin sa natitirang items
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# --- input helpers (dito pwede ang loop, hindi ito yung recursive functions) ---

def ask_whole_number(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"  Please enter a number from {minimum} to {maximum}.")


def show_menu():
    print("\n===== RECURSION TOOLKIT =====")
    print("Programmed by: John Patrick Mararac Comadre")
    print("[1] Factorial")
    print("[2] Fibonacci")
    print("[3] Sum of numbers 1 to n")
    print("[4] Search a list")
    print("[5] Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            n = ask_whole_number("Enter n (0-100): ", 0, 100)
            print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            # may limit kasi bumabagal ang fibonacci pag malaki ang n
            n = ask_whole_number("Enter n (1-25): ", 1, 25)
            print(f"Fibonacci number #{n} is {fibonacci(n)}")
            terms = fibonacci_terms(n)
            print(f"First {n} terms: {', '.join(str(t) for t in terms)}")
        elif choice == "3":
            n = ask_whole_number("Enter n (1-500): ", 1, 500)
            print(f"Sum of 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            raw = input("Enter items separated by commas (e.g. apple, mango, 5): ")
            items = [item.strip() for item in raw.split(",") if item.strip()]
            if not items:
                print("The list is empty.")
                continue
            target = input("Enter the value to search for: ").strip()
            found = search(items, target)
            print(f"List  : {items}")
            print(f"Search: '{target}' -> {found}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1 to 5.")


if __name__ == "__main__":
    main()
