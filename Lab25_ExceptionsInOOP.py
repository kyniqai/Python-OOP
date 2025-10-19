# Lab25_ExceptionsInOOP.py
# Title: Exception Handling in OOP Methods
# Purpose: Demonstrate how to handle exceptions within class methods.
# Every line includes comments to explain exception handling.

# Define a class 'Divider'
class Divider:
    # Method to divide two numbers with exception handling
    def divide(self, a, b):
        try:
            # Attempt division
            result = a / b
            # Print the result if division is successful
            print(f"Result: {result}")
        except ZeroDivisionError:
            # Handle division by zero error
            print("Error: Division by zero is not allowed!")
        except Exception as e:
            # Handle any other unexpected exceptions
            print(f"An error occurred: {e}")

# Create an instance of Divider
divider = Divider()
# Perform division with a valid divisor
divider.divide(10, 2)
# Perform division with zero as the divisor to trigger exception
divider.divide(10, 0)