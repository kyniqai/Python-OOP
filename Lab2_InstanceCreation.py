# Lab2_InstanceCreation.py
# Title: Instance Creation
# Purpose: Demonstrate how to create instance objects and access their attributes and methods.
# Each line is commented to explain the process.

# Define a class called 'Vehicle'
class Vehicle:
    # Constructor to initialize vehicle attributes
    def __init__(self, make, model):
        # Set the make attribute
        self.make = make
        # Set the model attribute
        self.model = model

    # Method to display vehicle details
    def show_details(self):
        # Print the make and model of the vehicle
        print(f"Vehicle: {self.make} {self.model}")

# Create instance objects of Vehicle
car1 = Vehicle("Toyota", "Corolla")  # First instance
car2 = Vehicle("Honda", "Civic")     # Second instance

# Call the method to display details of each vehicle
car1.show_details()
car2.show_details()