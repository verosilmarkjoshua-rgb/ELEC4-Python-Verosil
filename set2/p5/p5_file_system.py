# Name: Mark Joshua Verosil
# Section: IV-BSIT-A
# Activity: P5 - Student Information File System
# Date: December 4, 2026

import os

# The text file where student records are stored
FILENAME = "students.txt"

# List that holds all student records
students = []


# Load records from the file into the list
def load_students():
    # Only read the file if it exists
    if os.path.exists(FILENAME):
        file = open(FILENAME, "r")
        for line in file:
            line = line.strip()
            if line != "":
                # Split the line into 4 parts using "|"
                parts = line.split("|")
                student = {
                    "id": parts[0],
                    "name": parts[1],
                    "course": parts[2],
                    "average": float(parts[3])
                }
                students.append(student)
        file.close()


# Save all records from the list into the file
def save_students():
    file = open(FILENAME, "w")
    for student in students:
        file.write(student["id"] + "|" + student["name"] + "|" +
                   student["course"] + "|" + str(student["average"]) + "\n")
    file.close()


# Show one student's information
def show_student(student):
    print("------------------------------")
    print("Student ID:", student["id"])
    print("Full Name:", student["name"])
    print("Course/Section:", student["course"])
    print("General Average:", student["average"])


# Find a student by ID (returns None if not found)
def find_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None


# Add a new student
def add_student():
    print("\n===== ADD STUDENT =====")
    student_id = input("Enter Student ID: ").strip()

    # Check if the ID is empty or already used
    if student_id == "":
        print("Student ID cannot be empty!")
        return
    if find_student(student_id) != None:
        print("Student ID already exists!")
        return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()
    average = input("Enter General Average: ").strip()

    # Check if the average is a number from 0 to 100
    try:
        average = float(average)
    except ValueError:
        print("Invalid input! Average must be a number.")
        return

    if average < 0 or average > 100:
        print("Average must be between 0 and 100!")
        return

    # Make a new student and add it to the list
    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }
    students.append(student)
    save_students()
    print("\nStudent record successfully added!")


# Show all students
def display_students():
    print("\n===== ALL STUDENT RECORDS =====")
    if len(students) == 0:
        print("No student records found.")
    else:
        for student in students:
            show_student(student)


# Search a student by ID
def search_student():
    print("\n===== SEARCH STUDENT =====")
    student_id = input("Enter Student ID to search: ").strip()

    student = find_student(student_id)
    if student == None:
        print("Student ID not found.")
    else:
        print("\nStudent Found!")
        show_student(student)


# Update a student's information
def update_student():
    print("\n===== UPDATE STUDENT =====")
    student_id = input("Enter Student ID to update: ").strip()

    student = find_student(student_id)
    if student == None:
        print("Student ID not found.")
        return

    print("Leave a field blank to keep the current value.")
    new_name = input("Enter New Full Name (" + student["name"] + "): ").strip()
    new_course = input("Enter New Course/Section (" + student["course"] + "): ").strip()
    new_average = input("Enter New General Average (" + str(student["average"]) + "): ").strip()

    # Only change the fields that were typed in
    if new_name != "":
        student["name"] = new_name
    if new_course != "":
        student["course"] = new_course
    if new_average != "":
        try:
            average = float(new_average)
            if average < 0 or average > 100:
                print("Average must be between 0 and 100!")
                return
            student["average"] = average
        except ValueError:
            print("Invalid input! Average must be a number.")
            return

    save_students()
    print("\nStudent record successfully updated!")


# Main program
def main():
    load_students()

    print("====================================")
    print("   STUDENT INFORMATION FILE SYSTEM")
    print("   Name: Mark Joshua Verosil")
    print("   Section: IV-BSIT-A")
    print("====================================")

    while True:
        print("\n========== MAIN MENU ==========")
        print("[1] Add Student")
        print("[2] Display All Students")
        print("[3] Search Student by ID")
        print("[4] Update Student Information")
        print("[5] Exit")
        print("==============================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            print("\nThank you for using the program!")
            break
        else:
            print("Invalid choice! Please select from 1 to 5.")


# Run the program
main()