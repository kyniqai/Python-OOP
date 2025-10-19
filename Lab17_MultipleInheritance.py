# Lab17_MultipleInheritance.py
# Title: Multiple Inheritance
# Purpose: Demonstrate multiple inheritance by deriving a class from two base classes.
# Each line explains the inheritance and method resolution order.

# Define a base class 'Flyer'
class Flyer:
    # Method to indicate flying ability
    def fly(self):
        # Print a message indicating flying capability
        print("I can fly!")

# Define another base class 'Swimmer'
class Swimmer:
    # Method to indicate swimming ability
    def swim(self):
        # Print a message indicating swimming capability
        print("I can swim!")

# Derived class 'Duck' inheriting from both Flyer and Swimmer
class Duck(Flyer, Swimmer):
    # Method to demonstrate both flying and swimming abilities
    def display(self):
        # Call the fly method from Flyer
        self.fly()
        # Call the swim method from Swimmer
        self.swim()

# Create an instance of Duck and display its abilities
duck = Duck()
duck.display()