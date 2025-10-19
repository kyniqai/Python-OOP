# Lab16_InterfaceSimulation.py
# Title: Interface Simulation using Protocol
# Purpose: Demonstrate the simulation of interfaces using Python protocols.
# Every code line is commented for clarity.

from typing import Protocol

# Define a protocol named 'Flyable'
class Flyable(Protocol):
    # Method signature for 'fly'
    def fly(self) -> None:
        # No implementation in protocol
        ...

# Implement a class 'Airplane' adhering to the Flyable protocol
class Airplane:
    # Method that implements the fly behavior
    def fly(self) -> None:
        # Print message that airplane is flying
        print("Airplane is flying.")

# Implement another class 'Bird' adhering to the Flyable protocol
class Bird:
    # Method that implements the fly behavior
    def fly(self) -> None:
        # Print message that bird is flying
        print("Bird is flying.")

# Function that accepts any Flyable entity
def let_it_fly(entity: Flyable):
    # Call the fly method on the provided entity
    entity.fly()

# Create instances of Airplane and Bird
plane = Airplane()
sparrow = Bird()

# Demonstrate the interface simulation by calling let_it_fly
let_it_fly(plane)
let_it_fly(sparrow)