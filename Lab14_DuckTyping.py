# Lab14_DuckTyping.py
# Title: Duck Typing
# Purpose: Demonstrate duck typing by showing different classes with similar methods.
# Every line is commented to explain the concept of duck typing in Python.

# Define class 'Duck' with a quack method
class Duck:
    # Method to simulate a duck's quack
    def quack(self):
        # Print duck quack sound
        print("Quack, quack!")

# Define class 'Person' with a quack-like method
class Person:
    # Method that mimics quacking behavior
    def quack(self):
        # Print imitation of a duck's quack by a person
        print("I'm imitating a duck: Quack!")

# Function that calls quack on any object passed to it
def make_it_quack(entity):
    # Call the quack method of the passed object
    entity.quack()

# Create instances of Duck and Person
donald = Duck()
john = Person()

# Call the function demonstrating duck typing
make_it_quack(donald)
make_it_quack(john)