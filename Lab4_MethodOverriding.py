# Lab4_MethodOverriding.py
# Title: Method Overriding
# Purpose: Demonstrate how a derived class can override methods from its base class.
# Comments are added to clarify each step.

# Base class 'Shape'
class Shape:
    # Method to calculate area (generic, to be overridden)
    def area(self):
        # Print message indicating no specific area calculation
        print("Area cannot be defined for a generic shape.")

# Derived class 'Square' overriding the area method
class Square(Shape):
    # Constructor to initialize side length
    def __init__(self, side):
        # Set the side attribute
        self.side = side

    # Override the area method for Square
    def area(self):
        # Calculate area of a square (side * side)
        result = self.side * self.side
        # Print the area of the square
        print(f"Square area: {result}")

# Create an instance of Square with side length 5
square = Square(5)
# Call the overridden area method
square.area()