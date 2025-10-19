# Lab19_Composition.py
# Title: Composition
# Purpose: Demonstrate composition where a class contains objects of other classes.
# Every code comment explains how composition is implemented.

# Define class 'Engine'
class Engine:
    # Constructor to initialize engine type
    def __init__(self, engine_type):
        # Set the engine type
        self.engine_type = engine_type

    # Method to start the engine
    def start(self):
        # Print message indicating the engine has started
        print(f"Engine of type {self.engine_type} has started.")

# Define class 'Car' that uses composition to include an Engine
class Car:
    # Constructor to initialize the car with a given engine
    def __init__(self, engine):
        # Save the engine object as an attribute
        self.engine = engine

    # Method to start the car by starting its engine
    def start_car(self):
        # Call the start method of the engine
        self.engine.start()

# Create an instance of Engine
v8 = Engine("V8")
# Create an instance of Car using the engine instance
my_car = Car(v8)
# Start the car (which in turn starts the engine)
my_car.start_car()