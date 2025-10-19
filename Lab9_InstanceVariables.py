# Lab9_InstanceVariables.py
# Title: Instance Variables
# Purpose: Demonstrate the use of instance variables and how each object maintains its own state.
# All code lines are commented to explain the behavior.

# Define a class 'Employee'
class Employee:
    # Constructor to initialize name and salary attributes for the employee
    def __init__(self, name, salary):
        # Save the name attribute for the instance
        self.name = name
        # Save the salary attribute for the instance
        self.salary = salary

    # Method to display employee information
    def display_employee(self):
        # Print the employee's name and salary
        print(f"Employee: {self.name}, Salary: {self.salary}")

# Create individual Employee instances with different states
emp1 = Employee("John", 50000)
emp2 = Employee("Jane", 60000)

# Call method to display each employee's information
emp1.display_employee()
emp2.display_employee()