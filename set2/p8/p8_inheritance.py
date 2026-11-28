# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P8 - Inheritance and Polymorphism
# Date     : November 29, 2026
# ============================================================


# PARENT CLASS
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"Hi, I am {self.name}, {self.age} years old."


# CHILD CLASS 1 - nagmana kay Person
class Student(Person):
    def __init__(self, name, age, student_id, course, year_level):
        super().__init__(name, age)   # tawagin muna ang __init__ ni Person
        self.student_id = student_id
        self.course = course
        self.year_level = year_level

    # override ng introduce() ni Person
    def introduce(self):
        return (f"Hi, I am {self.name}, a {self.year_level} {self.course} student "
                f"(ID: {self.student_id}). I am {self.age} years old.")


# CHILD CLASS 2 - nagmana kay Person
class Teacher(Person):
    def __init__(self, name, age, subject, years_teaching):
        super().__init__(name, age)
        self.subject = subject
        self.years_teaching = years_teaching

    # override - iba ang output
    def introduce(self):
        return (f"Good day! I am {self.name}, and I teach {self.subject}. "
                f"I have been teaching for {self.years_teaching} years.")


# CHILD CLASS 3 - bonus, may sariling dagdag din
class Staff(Person):
    def __init__(self, name, age, office):
        super().__init__(name, age)
        self.office = office

    def introduce(self):
        # gumamit din ng introduce() ng parent tapos dinagdagan
        return super().introduce() + f" I work at the {self.office}."


def main():
    print("===== INHERITANCE AND POLYMORPHISM =====")
    print("Programmed by: John Patrick Mararac Comadre\n")

    # magkakaibang klase ng object pero lahat ay Person
    people = [
        Person("Ana Reyes", 45),
        Student("John Patrick Comadre", 21, "2023-001", "BSIT", "4th year"),
        Teacher("Liza Mendoza", 34, "Python Programming", 8),
        Student("Maria Santos", 20, "2023-002", "BSIT", "4th year"),
        Staff("Pedro Garcia", 38, "Registrar's Office"),
    ]

    # POLYMORPHISM - iisang method call, iba-iba ang output depende sa class
    for person in people:
        print(f"[{type(person).__name__}] {person.introduce()}")

    # pinapakita na lahat ay galing kay Person
    print("\nIs every object a Person?")
    for person in people:
        print(f"  {person.name:<22} -> {isinstance(person, Person)}")


if __name__ == "__main__":
    main()


# ------------------------------------------------------------
# INHERITANCE AT POLYMORPHISM SA PROGRAM KO
# Ang Person ang parent class na may name, age, at introduce(). Ang Student,
# Teacher, at Staff ay child classes na nagmana kay Person, kaya hindi ko na
# inulit ang name at age - tinawag ko lang ang super().__init__(name, age) at
# nagdagdag ng sariling attributes tulad ng course at subject. Ni-override ko
# ang introduce() sa bawat child class para iba-iba ang sinasabi nila. Sa
# main(), nilagay ko silang lahat sa iisang list at tinawag ang introduce() sa
# loop - iisang method call lang pero iba-iba ang output, yan ang polymorphism.
# ------------------------------------------------------------
