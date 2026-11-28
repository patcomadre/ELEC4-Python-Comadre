# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P4 - Safe Menu Program (Exceptions)
# Date     : November 28, 2026
# ============================================================


def divide_numbers():
    try:
        dividend = float(input("Enter the first number (dividend): "))
        divisor = float(input("Enter the second number (divisor): "))
        result = dividend / divisor
    except ValueError:
        # pag hindi number tinype, halimbawa "abc"
        print("Error: Please enter numbers only.")
    except ZeroDivisionError:
        # pag 0 yung divisor
        print("Error: You cannot divide by zero.")
    else:
        # tatakbo lang to pag walang error sa try
        print(f"Result: {dividend:g} / {divisor:g} = {result:g}")
    finally:
        # lagi tong tatakbo, may error man o wala
        print("[Division operation finished]")


def open_file():
    file_name = input("Enter the file name to open: ").strip()
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            contents = file.read()
    except FileNotFoundError:
        print(f"Error: The file '{file_name}' does not exist.")
    except PermissionError:
        print(f"Error: You do not have permission to open '{file_name}'.")
    except IsADirectoryError:
        print(f"Error: '{file_name}' is a folder, not a file.")
    except OSError as error:
        print(f"Error: Could not open the file ({error}).")
    else:
        print(f"\n----- Contents of {file_name} -----")
        print(contents if contents else "(file is empty)")
        print("-" * (24 + len(file_name)))
    finally:
        print("[Open file operation finished]")


# magre-raise ng ValueError pag hindi 1, 2, o 3
def get_menu_choice():
    choice = int(input("Choose an option (1-3): "))
    if choice not in (1, 2, 3):
        raise ValueError("out of range")
    return choice


def show_menu():
    print("\n===== SAFE MENU PROGRAM =====")
    print("Programmed by: John Patrick Mararac Comadre")
    print("[1] Divide two numbers")
    print("[2] Open a file")
    print("[3] Exit")


def main():
    while True:
        show_menu()
        try:
            choice = get_menu_choice()
        except ValueError:
            print("Invalid menu choice. Please enter 1, 2, or 3.")
            continue  # balik ulit sa menu

        if choice == 1:
            divide_numbers()
        elif choice == 2:
            open_file()
        else:
            print("Goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # para pag nag Ctrl+C, hindi pa rin magka-crash
        print("\nProgram stopped by user. Goodbye!")
