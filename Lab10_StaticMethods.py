# Lab10_StaticMethods.py
# Title: Static Methods
# Purpose: Demonstrate the use of @staticmethod for methods not requiring access to instance data.
# Each line includes comments to explain the specifics.

# Define a class 'MathOperations'
class MathOperations:
    # Static method to add two numbers. No self parameter is required.
    @staticmethod
    def add(a, b):
        # Return the sum of a and b
        return a + b

# Call the static method without creating an instance
result = MathOperations.add(10, 5)  # Should return 15
# Print the result of the static method call
print(f"Addition Result: {result}")