# Lab1_ClassDefinition.py
# Title: Class Definition
# Purpose: Demonstrate how to define a basic class in Python.
# Each line of code is commented for clarity.

# Define a simple class named 'Animal'
class Animal:
    # Class constructor method (initializer)
    def __init__(self, name):
        # Initialize an instance variable 'name'
        self.name = name

    # A method to display the animal's name
    def display_name(self):
        # Print the name of the animal
        print(f"Animal name: {self.name}")

# Create an instance of Animal
dog = Animal("Buddy")  # Instantiate an Animal with the name "Buddy"
# Call display_name to show the animal's name
dog.display_name()