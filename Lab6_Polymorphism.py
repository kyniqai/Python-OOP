# Lab6_Polymorphism.py
# Title: Polymorphism
# Purpose: Demonstrate polymorphism by using a common interface method in different classes.
# Every line is commented to explain the polymorphic behavior.

# Define a base class 'Bird'
class Bird:
    # Method to describe sound; designed to be overridden
    def sound(self):
        # Print a default message
        print("Some generic bird sound")

# Define a derived class 'Parrot' that overrides sound().
class Parrot(Bird):
    # Override the sound method to provide a specific sound
    def sound(self):
        # Print sound specific to Parrot
        print("Parrot says: Squawk!")

# Define another derived class 'Sparrow' that overrides sound().
class Sparrow(Bird):
    # Override the sound method to provide a specific sound
    def sound(self):
        # Print sound specific to Sparrow
        print("Sparrow chirps: Chirp chirp!")

# Create a list of different Bird objects
birds = [Parrot(), Sparrow(), Bird()]

# Loop through the birds list and call the sound method (demonstrating polymorphism)
for bird in birds:
    # Call the polymorphic method sound()
    bird.sound()