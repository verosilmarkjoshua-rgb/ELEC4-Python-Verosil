# Name: Mark Joshua Verosil
# Section: IV-BSIT-A
# Activity: P7 - Student Management System with Classes
# Date: December 4, 2026


# SUBJECT CLASS
# A class is like a blueprint. Each Subject has a name and a code.
class Subject:
    def __init__(self, subject_name, subject_code):
        self.subject_name = subject_name
        self.subject_code = subject_code

    def display_subject(self):
        print(self.subject_code, "-", self.subject_name)


# STUDENT CLASS
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course
        # The two underscores make the grade private,
        # so it can only be changed using set_grade()
        self.__grade = grade

    # Show the student's information
    def display_info(self):
        print("\nStudent ID:", self.student_id)
        print("Name:", self.name)
        print("Course:", self.course)
        print("General Average:", self.__grade)

    # Change the student's name and course
    def update_info(self, name, course):
        self.name = name
        self.course = course
        print("Student information updated successfully!")

    # Get the private grade
    def get_grade(self):
        return self.__grade

    # Change the private grade, but only if it is from 0 to 100
    def set_grade(self, new_grade):
        if new_grade >= 0 and new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated to", new_grade)
        else:
            print("Invalid grade! Grade must be between 0 and 100.")


# SECTION CLASS
# A Section holds a list of Student objects
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Add a student to the section
    def add_student(self, student):
        self.students.append(student)

    # Show all students in the section
    def display_students(self):
        print("\n========== SECTION:", self.section_name, "==========")
        for student in self.students:
            student.display_info()
        print("\nTotal Students:", len(self.students))


# MAIN PROGRAM
def main():
    # Create two subject objects
    subject1 = Subject("System Administration", "SA-101")
    subject2 = Subject("Object-Oriented Programming", "OOP")

    print("===== SCHOOL MANAGEMENT SYSTEM =====")
    print("\nAvailable Subjects:")
    subject1.display_subject()
    subject2.display_subject()

    # Create a section object
    section = Section("IV-BSIT-A")

    # Create three student objects
    student1 = Student("2026001", "Nami Fish", "BSIT", 92)
    student2 = Student("2026002", "Ezreal Santos", "BSIT", 89)
    student3 = Student("2026003", "Lucian Soul", "BSIT", 85)

    # Add the students to the section
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Update one student's information and grade
    print("\n===== UPDATING STUDENT =====")
    student2.update_info("Ezreal Santos", "BSIT - IV-A")
    student2.set_grade(95)

    # Try an invalid grade to show the validation
    print("\n===== TESTING INVALID GRADE =====")
    student2.set_grade(150)

    # Show all students
    print("\n===== STUDENT RECORDS =====")
    section.display_students()


# Run the program
main()