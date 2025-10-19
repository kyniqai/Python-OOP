# Lab20_Aggregation.py
# Title: Aggregation
# Purpose: Demonstrate aggregation where objects are associated but not lifecycle-bound.
# Each line is commented to show the relationship between objects.

# Define class 'Department'
class Department:
    # Constructor to initialize department name
    def __init__(self, name):
        # Save the department name
        self.name = name

# Define class 'Employee' that is aggregated in Department
class Employee:
    # Constructor to initialize employee with a name and department
    def __init__(self, name, department):
        # Set the employee's name
        self.name = name
        # Set the department (aggregation, not compositional ownership)
        self.department = department

    # Method to display the employee and their department
    def display(self):
        # Print the employee name and associated department name
        print(f"Employee: {self.name} works in {self.department.name} department")

# Create a Department instance
dept = Department("HR")
# Create Employee instances belonging to the department
emp1 = Employee("Alice", dept)
emp2 = Employee("Bob", dept)
# Display each employee's information
emp1.display()
emp2.display()