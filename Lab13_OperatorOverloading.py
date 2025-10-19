# Lab13_OperatorOverloading.py
# Title: Operator Overloading
# Purpose: Demonstrate how to overload operators in Python using special methods.
# All code lines are commented to describe how operator overloading works.

# Define a class 'Vector' to demonstrate operator overloading
class Vector:
    # Constructor initializing x and y components of the vector
    def __init__(self, x, y):
        # Set the x component
        self.x = x
        # Set the y component
        self.y = y

    # Overload the addition operator to add two vectors
    def __add__(self, other):
        # Return a new Vector with the summed x and y values
        return Vector(self.x + other.x, self.y + other.y)

    # Overload the string representation for printing
    def __str__(self):
        # Return a string representation of the vector
        return f"Vector({self.x}, {self.y})"

# Create two vector instances
v1 = Vector(2, 3)
v2 = Vector(4, 5)
# Add two vectors using overloaded operator
v3 = v1 + v2
# Print the resulting vector
print(v3)