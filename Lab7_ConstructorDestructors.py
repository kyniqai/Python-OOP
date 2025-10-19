# Lab7_ConstructorDestructors.py
# Title: Constructors and Destructors
# Purpose: Demonstrate the use of __init__ (constructor) and __del__ (destructor) in a class.
# Each code line is commented to explain the object lifecycle.

# Define a class 'Resource' to simulate resource allocation and cleanup.
class Resource:
    # Constructor: Called when an instance is created.
    def __init__(self, name):
        # Save the resource name
        self.name = name
        # Print a message indicating resource allocation.
        print(f"Resource {self.name} has been created.")

    # Destructor: Called when an instance is destroyed.
    def __del__(self):
        # Print a message indicating resource cleanup.
        print(f"Resource {self.name} has been destroyed.")

# Create an instance of Resource
res = Resource("FileHandler")
# Delete the instance explicitly to call the destructor
del res