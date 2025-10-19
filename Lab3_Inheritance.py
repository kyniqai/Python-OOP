# Lab3_Inheritance.py
# Title: Inheritance
# Purpose: Demonstrate basic inheritance in Python.
# Each line has comments to detail the inheritance process.

# Base class 'Person'
class Person:
    # Constructor to initialize name and age attributes
    def __init__(self, name, age):
        # Initialize name
        self.name = name
        # Initialize age
        self.age = age

    # Method to display person info
    def show_info(self):
        # Print the person's details
        print(f"Name: {self.name}, Age: {self.age}")

# Derived class 'Student' inheriting from Person
class Student(Person):
    # Constructor to initialize additional attribute 'student_id'
    def __init__(self, name, age, student_id):
        # Call the base class constructor
        super().__init__(name, age)
        # Initialize student_id
        self.student_id = student_id

    # Method to display student info
    def show_student_info(self):
        # Print student's details along with student_id
        print(f"Name: {self.name}, Age: {self.age}, Student ID: {self.student_id}")

# Create an instance of Student
student = Student("Alice", 20, "S1001")
# Call methods to display student information
student.show_info()
student.show_student_info()