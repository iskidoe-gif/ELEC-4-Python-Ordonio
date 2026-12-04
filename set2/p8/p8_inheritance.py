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
