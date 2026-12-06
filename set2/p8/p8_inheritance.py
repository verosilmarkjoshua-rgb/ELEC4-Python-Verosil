# Name: Mark Joshua Verosil
# Section: IV-BSIT-A
# Activity: P8 - Inheritance and Polymorphism
# Date: December 4, 2026


# PARENT CLASS
# Person holds the things every person has: a name and an age
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("Hello! My name is", self.name, "and I am", self.age, "years old.")


# CHILD CLASS: STUDENT
# (Person) means Student inherits everything from Person
class Student(Person):
    def __init__(self, name, age, student_id, course):
        # super().__init__ sets the name and age using the Person class
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Override: this replaces the introduce() method from Person
    def introduce(self):
        print("\n===== STUDENT INTRODUCTION =====")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)
        print("I am a student learning Python programming.")


# CHILD CLASS: TEACHER
class Teacher(Person):
    def __init__(self, name, age, employee_id, subject):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.subject = subject

    # Override: this also replaces the introduce() method from Person
    def introduce(self):
        print("\n===== TEACHER INTRODUCTION =====")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Subject:", self.subject)
        print("I am a teacher who guides students in learning.")


# MAIN PROGRAM
def main():
    print("===== INHERITANCE AND POLYMORPHISM =====")

    # Create two students and one teacher
    student1 = Student("Mark Joshua Verosil", 21, "2026001", "BS Information Technology")
    student2 = Student("Zed Malik", 20, "2026002", "BS Information Technology")
    teacher1 = Teacher("Kassadin Abalos", 35, "T1001", "Python Programming")

    # Put different kinds of objects in one list
    people = [student1, student2, teacher1]

    # Polymorphism: the same introduce() call gives a different result
    # depending on whether the object is a Student or a Teacher
    print("\n===== PEOPLE INFORMATION =====")
    for person in people:
        person.introduce()


# Run the program
main()


# EXPLANATION:
# This program demonstrates inheritance because the Student and Teacher
# classes inherit common attributes such as name and age from Person.
# Both child classes use super().__init__() to initialize the parent attributes.
# It demonstrates polymorphism because Student and Teacher override the
# introduce() method to display different information.
# The program calls the same introduce() method on different objects in one list.
