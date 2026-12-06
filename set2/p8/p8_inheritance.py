# Full name: Cristopherson T. Domantay
# Section: IV-BSIT-C


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I'm {self.name}, age {self.age}."


class Student(Person):
    def __init__(self, name, age, program):
        super().__init__(name, age)
        self.program = program

    def introduce(self):
        return f"{super().introduce()} I study {self.program}."


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        return f"{super().introduce()} I teach {self.subject}."


def main():
    people = [
        Student("Cristopherson Domantay", 21, "Information Technology"),
        Teacher("Tope Pogi", 30, "Python Programming"),
    ]
    for person in people:
        print(person.introduce())


if __name__ == "__main__":
    main()

# Student and Teacher inherit name and age from Person.
# Both constructors call super().__init__ to set those common attributes.
# The loop calls introduce the same way on each object, and Python uses the override
# selected by that object's class.
