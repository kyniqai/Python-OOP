# Lab23_MagicMethods.py
# Title: Magic Methods (__str__ and __repr__)
# Purpose: Demonstrate the use of magic methods __str__ and __repr__ for custom string representation.
# Each line includes comments to explain the magic methods.

# Define class 'Person'
class Person:
    # Constructor to initialize a person with a name and age
    def __init__(self, name, age):
        # Set name
        self.name = name
        # Set age
        self.age = age

    # __repr__ should return an unambiguous representation of the object.
    def __repr__(self):
        # Return string representation with details
        return f"Person(name='{self.name}', age={self.age})"

    # __str__ returns a nicely printable string representation of the object.
    def __str__(self):
        # Return a friendly string representation
        return f"{self.name}, {self.age} years old"

# Create an instance of Person
person = Person("Bob", 30)
# Print using __repr__ implicitly
print(repr(person))
# Print using __str__ implicitly
print(person)