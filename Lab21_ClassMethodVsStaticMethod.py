# Lab21_ClassMethodVsStaticMethod.py
# Title: Class Method vs Static Method
# Purpose: Contrast class methods and static methods with practical examples.
# Each code line includes comments to clarify the differences.

# Define class 'Example'
class Example:
    # Class variable to store a counter
    count = 0

    # Constructor increments the counter for each instance
    def __init__(self):
        Example.count += 1

    # Class method to return the count of instances created
    @classmethod
    def get_count(cls):
        # Return the class-level count
        return cls.count

    # Static method to add two numbers
    @staticmethod
    def add(a, b):
        # Return the sum of a and b
        return a + b

# Create instances of Example
ex1 = Example()
ex2 = Example()

# Use class method to get the count of instances
print(f"Instance Count: {Example.get_count()}")

# Use static method to add two numbers
print(f"Addition using static method: {Example.add(5, 7)}")