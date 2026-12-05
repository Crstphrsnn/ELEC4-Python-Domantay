# Full name: Cristopherson T. Domantay
# Section: IV-BSIT-C

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or not 0 <= grade <= 100:
            raise ValueError("The grade must be a number from 0 to 100.")
        self.__grade = grade

    def update(self, name, grade):
        self.set_grade(grade)
        self.name = name

    def display(self):
        print(f"{self.student_id} | {self.name} | {self.get_grade():.2f}")


class Subject:
    def __init__(self, code, title):
        self.code = code
        self.title = title


class Section:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display(self):
        print(f"{self.name} | {self.subject.code} {self.subject.title}")
        for student in self.students:
            student.display()


def main():
    subject = Subject("ELEC 4", "Python Programming")
    section = Section("Sample Section", subject)
    ana = Student("S001", "Ana Reyes", 88)
    section.add_student(ana)
    section.add_student(Student("S002", "Juan Cruz", 82))
    section.add_student(Student("S003", "Lina Santos", 91))

    print(f"Ana's original grade: {ana.get_grade()}")
    ana.update("Ana Reyes", 94)
    try:
        ana.set_grade(105)
    except ValueError as error:
        print(f"Rejected update: {error}")
    section.display()


if __name__ == "__main__":
    main()
