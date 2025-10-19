# Lab11_ClassMethods.py
# Title: Class Methods
# Purpose: Demonstrate the use of @classmethod which receives the class as the first argument.
# Detailed comments explain each step.

# Define a class 'Book'
class Book:
    # Class variable to represent a library name
    library = "Central Library"

    # Constructor to initialize book title
    def __init__(self, title):
        # Save the title for the instance
        self.title = title

    # Class method to change the library name for all instances
    @classmethod
    def set_library(cls, new_library):
        # Set the class variable to new_library
        cls.library = new_library

    # Method to display book details
    def display(self):
        # Print the title and the library from which it belongs
        print(f"Book: {self.title}, Library: {Book.library}")

# Create a Book instance
b = Book("OOP in Python")
# Display the initial library
b.display()
# Change the library using the class method
Book.set_library("Downtown Library")
# Display updated library information
b.display()