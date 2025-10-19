# Lab12_Properties.py
# Title: Properties using @property
# Purpose: Demonstrate the use of @property to control attribute access.
# Every line includes a comment to describe the property functionality.

# Define a class 'Temperature'
class Temperature:
    # Constructor to initialize temperature in Celsius
    def __init__(self, celsius):
        # Set the initial temperature in Celsius (private attribute)
        self.__celsius = celsius

    # Getter for temperature property
    @property
    def celsius(self):
        # Return the temperature value in Celsius
        return self.__celsius

    # Setter for temperature property
    @celsius.setter
    def celsius(self, value):
        # Validate and set the temperature to a new value
        if value < -273.15:
            # Print error message for invalid temperature value
            print("Temperature below -273.15 is not possible!")
        else:
            # Set new valid temperature value
            self.__celsius = value

    # Getter to convert Celsius to Fahrenheit
    @property
    def fahrenheit(self):
        # Convert celsius to fahrenheit using formula
        return (self.__celsius * 9/5) + 32

# Create an instance of Temperature with valid starting value
temp = Temperature(25)
# Access celsius property
print(f"Celsius: {temp.celsius}")
# Access fahrenheit property
print(f"Fahrenheit: {temp.fahrenheit}")
# Try setting an invalid temperature
temp.celsius = -300  # Should trigger validation
# Set a valid new temperature
temp.celsius = 30
# Display updated values
print(f"New Celsius: {temp.celsius}, New Fahrenheit: {temp.fahrenheit}")