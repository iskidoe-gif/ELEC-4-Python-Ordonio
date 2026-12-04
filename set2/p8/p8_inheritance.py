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


# Create Objects
person1 = Person("Suyou", 30)

student1 = Student("Zilong Zhei", 21, "2023-001", "BSIT")
student2 = Student("Ling Santos", 20, "2023-002", "BSCS")

teacher1 = Teacher("Mr. Hanzo", 35, "TCH-001", "Programming")
teacher2 = Teacher("Ms. Selena", 32, "TCH-002", "Database Management")

# Polymorphism: Store different objects in one list
people = [person1, student1, student2, teacher1, teacher2]

# Call introduce() for each object
print("===== PERSON INTRODUCTIONS =====")

for person in people:
    person.introduce()
    print("-----------------------------")

# Explanation:
# This program demonstrates inheritance because Student and Teacher
# inherit the common attributes and methods from the Person class.
# The super() function allows the child classes to use the parent
# class constructor while adding their own attributes.
# Polymorphism is demonstrated by calling the same introduce() method
# on different objects, producing different outputs through method overriding.