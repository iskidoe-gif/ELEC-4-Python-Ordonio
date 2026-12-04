## Jonathan L. Ordonio
# IV-BSIT-V
# P5: Student Information File System
# Dec. 1, 2026

import os

FILENAME = "students.txt"
students = []

# Load existing student records
def load_records():
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                try:
                    data = line.strip().split("|")

                    if len(data) != 4:
                        continue

                    average = float(data[3])

                    student = {
                        "id": data[0],
                        "name": data[1],
                        "course": data[2],
                        "average": average
                    }

                    students.append(student)

                except ValueError:
                    print("Skipping invalid student record.")

    except FileNotFoundError:
        print("students.txt not found. Starting with an empty list.")

    except OSError as e:
        print("Error reading file:", e)

# Save student records
def save_records():
    try:
        with open(FILENAME, "w") as file:
            for student in students:
                file.write(
                    f"{student['id']}|{student['name']}|"
                    f"{student['course']}|{student['average']}\n"
                )

        return True

    except OSError as e:
        print("Error saving records:", e)
        return False

# Get valid general average
def get_average():
    while True:
        try:
            average = float(input("Enter General Average: "))

            if 0 <= average <= 100:
                return average
            else:
                print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a numeric value.")

# Add student
def add_student():
    print("\n--- ADD STUDENT ---")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    for student in students:
        if student["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if not name or not course:
        print("Name and Course/Section cannot be empty.")
        return

    average = get_average()

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(student)

    if save_records():
        print("\nStudent record added successfully!")
    else:
        students.remove(student)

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

    student_id = input("Enter Student ID to search: ").strip()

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

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("\nStudent Found!")
            print("Current Name:", student["name"])
            print("Current Course:", student["course"])
            print("Current Average:", student["average"])

            print("\nEnter New Information:")

            name = input("Enter New Full Name: ").strip()
            course = input("Enter New Course/Section: ").strip()

            if not name or not course:
                print("Name and Course/Section cannot be empty.")
                return

            average = get_average()

            old_data = student.copy()

            student["name"] = name
            student["course"] = course
            student["average"] = average

            if save_records():
                print("\nStudent information updated successfully!")
            else:
                student.update(old_data)

            return

    print("\nStudent record not found.")

# Main program
load_records()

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
        print("\nThank you for using the Student Information System!")
        print("Program closed.")
        break

    else:
        print("Invalid choice! Please select 1-5.")