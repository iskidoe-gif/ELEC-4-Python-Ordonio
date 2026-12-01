## Jonathan L. Ordonio
# IV-BSIT-V
# P5: Student Information File System
# Dec. 1, 2026

import os

FILENAME = "students.txt"
students = []

# Load existing student records
if os.path.exists(FILENAME):
    with open(FILENAME, "r") as file:
        for line in file:
            data = line.strip().split("|")

            if len(data) == 4:
                student = {
                    "id": data[0],
                    "name": data[1],
                    "course": data[2],
                    "average": float(data[3])
                }
                students.append(student)

# Save student records
def save_records():
    with open(FILENAME, "w") as file:
        for student in students:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )

# Add student
def add_student():
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ")
    name = input("Enter Full Name: ")
    course = input("Enter Course/Section: ")
    average = float(input("Enter General Average: "))

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(student)
    save_records()

    print("\nStudent record added successfully!")

# Display all students
def display_students():
    print("\n--- STUDENT RECORDS ---")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("----------------------------")
        print("Student ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])

# Search student by ID
def search_student():
    print("\n--- SEARCH STUDENT ---")

    student_id = input("Enter Student ID to search: ")

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("----------------------------")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("\nStudent record not found.")

# Update student information
def update_student():
    print("\n--- UPDATE STUDENT ---")

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            print("\nStudent Found!")
            print("Current Name:", student["name"])
            print("Current Course:", student["course"])
            print("Current Average:", student["average"])

            print("\nEnter New Information:")

            student["name"] = input("Enter New Full Name: ")
            student["course"] = input("Enter New Course/Section: ")
            student["average"] = float(
                input("Enter New General Average: ")
            )

            save_records()

            print("\nStudent information updated successfully!")
            return

    print("\nStudent record not found.")

# Main menu

# Main menu
while True:
    print("\n===== STUDENT INFORMATION SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student Information")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        print("Program closed.")
        break
    else:
        print("Invalid choice. Please try again.")