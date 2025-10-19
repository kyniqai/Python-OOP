# Lab15_AbstractClasses.py
# Title: Abstract Classes
# Purpose: Demonstrate abstract classes using the 'abc' module.
# Each code line includes comments explaining the abstract base class implementation.

from abc import ABC, abstractmethod

# Define an abstract class 'Vehicle' which cannot be instantiated directly.
class Vehicle(ABC):
    # Abstract method that must be implemented in derived classes.
    @abstractmethod
    def drive(self):
        # This is an abstract method - no implementation here.
        pass

# Define a derived class 'Car' that implements the abstract method.
class Car(Vehicle):
    # Implement the drive method with specific behavior.
    def drive(self):
        # Print how a car drives
        print("Car is driving on the road.")

# Create an instance of Car and call the drive method
car = Car()
car.drive()