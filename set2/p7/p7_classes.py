# ============================================================
# Name     : John Patrick Mararac Comadre
# Section  : IV-BSIT A
# Activity : P7 - Student Management System with Classes
# Date     : November 29, 2026
# ============================================================


class Subject:
    def __init__(self, code, title, units):
        self.code = code
        self.title = title
        self.units = units

    def display_info(self):
        print(f"  {self.code:<10}{self.title:<32}{self.units} units")


class Student:
    # class variable - pare-pareho sa lahat ng Student objects
    passing_grade = 75

    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        self.__grade = 0          # private attribute (may double underscore)
        self.set_grade(grade)     # dumadaan sa validation

    # getter - para mabasa yung private na grade
    def get_grade(self):
        return self.__grade

    # setter - nire-reject ang invalid na grade
    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True
        print(f"  [Rejected] Invalid grade '{new_grade}' for {self.name}. Must be 0-100.")
        return False

    def get_status(self):
        return "PASSED" if self.__grade >= Student.passing_grade else "FAILED"

    def display_info(self):
        print(f"  {self.student_id:<10}{self.name:<26}{self.course:<12}"
              f"{self.__grade:>6.2f}  {self.get_status()}")

    # pang-update ng info; None ibig sabihin hindi papalitan
    def update_info(self, name=None, course=None):
        if name:
            self.name = name
        if course:
            self.course = course


class Section:
    def __init__(self, name, adviser):
        self.name = name
        self.adviser = adviser
        self.students = []   # dito naka-store yung Student objects
        self.subjects = []   # dito naka-store yung Subject objects

    def add_student(self, student):
        self.students.append(student)

    def add_subject(self, subject):
        self.subjects.append(subject)

    def find_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                return s
        return None

    def get_class_average(self):
        if not self.students:
            return 0
        return sum(s.get_grade() for s in self.students) / len(self.students)

    def list_students(self):
        print(f"\nSection: {self.name}   Adviser: {self.adviser}   "
              f"Passing grade: {Student.passing_grade}")
        print(f"  {'ID':<10}{'Name':<26}{'Course':<12}{'Grade':>6}  Status")
        print("  " + "-" * 62)
        for s in self.students:
            s.display_info()
        print(f"  Total students: {len(self.students)}   "
              f"Class average: {self.get_class_average():.2f}")

    def list_subjects(self):
        print(f"\nSubjects of {self.name}:")
        for subject in self.subjects:
            subject.display_info()


def main():
    print("===== STUDENT MANAGEMENT SYSTEM (CLASSES) =====")
    print("Programmed by: John Patrick Mararac Comadre")

    # gumawa ng Section at Subjects
    section = Section("IV-BSIT A", "Ms. Liza Mendoza")
    section.add_subject(Subject("ELEC 4", "Python Programming", 3))
    section.add_subject(Subject("ELEC 3", "Node.js", 3))

    # gumawa ng 3 Student objects
    s1 = Student("2023-001", "John Patrick Comadre", "BSIT", 88)
    s2 = Student("2023-002", "Maria Santos", "BSIT", 92)
    s3 = Student("2023-003", "Juan Cruz", "BSIT", 72)
    for s in (s1, s2, s3):
        section.add_student(s)

    section.list_subjects()

    print("\n--- BEFORE UPDATE ---")
    section.list_students()

    # i-update si Juan Cruz
    print("\n--- UPDATING Juan Cruz (2023-003) ---")
    student = section.find_student("2023-003")
    student.update_info(name="Juan Dela Cruz", course="BSCS")
    print("  Trying to set grade to 150...")
    student.set_grade(150)          # mare-reject
    print("  Trying to set grade to 80...")
    if student.set_grade(80):       # tatanggapin
        print(f"  Grade updated. New grade: {student.get_grade()}")

    # hindi ma-access ng diretso yung private attribute
    print("\n--- ACCESSING THE PRIVATE ATTRIBUTE DIRECTLY ---")
    try:
        print(student.__grade)
    except AttributeError:
        print("  AttributeError: __grade is private. Use get_grade() instead.")

    print("\n--- AFTER UPDATE ---")
    section.list_students()


if __name__ == "__main__":
    main()
