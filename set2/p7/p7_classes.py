# Jonathan L. Ordonio
# IV-BSIT-V
# P7: Student Management System with Classes
# Dec. 4, 2026

# Subject Class
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")


# Student Class
class Student:
    def __init__(self, student_id, name, age, grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.__grade = 0
        self.set_grade(grade)

    # Getter method for private grade
    def get_grade(self):
        return self.__grade

    # Setter method with validation
    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            print("Invalid grade! Grade must be a number.")
            return False

        if grade < 0 or grade > 100:
            print("Invalid grade! Grade must be between 0 and 100.")
            return False

        self.__grade = grade
        return True

    # Update student information
    def update_info(self, name=None, age=None):
        if name is not None:
            self.name = name

        if age is not None:
            if age > 0:
                self.age = age
            else:
                print("Invalid age!")

    # Display student information
    def display_info(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.get_grade()}")


# Section Class
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Add a student to the section
    def add_student(self, student):
        self.students.append(student)

    # Display all students in the section
    def display_students(self):
        print("\n===== SECTION INFORMATION =====")
        print(f"Section: {self.section_name}")
        print(f"Subject: {self.subject.subject_name}")
        print(f"Subject Code: {self.subject.subject_code}")

        print("\n===== STUDENT LIST =====")

        for student in self.students:
            print("-------------------------")
            student.display_info()
