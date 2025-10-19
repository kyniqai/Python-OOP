# Lab22_DataClasses.py
# Title: Data Classes
# Purpose: Demonstrate use of the @dataclass decorator to simplify class creation.
# Each code line is commented to explain the automation provided by dataclasses.

from dataclasses import dataclass

# Decorate the class with @dataclass to automatically generate __init__, __repr__, etc.
@dataclass
class Point:
    # Define fields for the dataclass
    x: int  # x-coordinate
    y: int  # y-coordinate

# Create an instance of Point
p = Point(10, 20)  # Instantiation using the automatically created __init__
# Print the Point instance showing the auto-generated __repr__
print(p)