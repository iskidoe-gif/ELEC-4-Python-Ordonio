# Jonathan L. Ordonio
# IV-BSIT-V
# P8: Inheritance and Polymorphism
# Dec. 4, 2026


# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name} and I am {self.age} years old.")


# Student Child Class
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override introduce() method
    def introduce(self):
        print(f"Hi! I am {self.name}, a {self.course} student.")
        print(f"My Student ID is {self.student_id}.")


# Teacher Child Class
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Override introduce() method
    def introduce(self):
        print(f"Good day! I am {self.name}, a teacher.")
        print(f"I teach {self.subject}. My Employee ID is {self.employee_id}.")
