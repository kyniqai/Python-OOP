# Lab27_SingletonPattern.py
# Title: Singleton Pattern
# Purpose: Demonstrate the Singleton design pattern in Python.
# Each code line is commented to show how only one instance can exist.

# Define a Singleton metaclass
class SingletonMeta(type):
    # Dictionary to hold single instances of classes
    _instances = {}
    # Override __call__ method to control instance creation
    def __call__(cls, *args, **kwargs):
        # If an instance does not exist for the class, create one.
        if cls not in cls._instances:
            # Create a new instance
            cls._instances[cls] = super().__call__(*args, **kwargs)
        # Return the singleton instance
        return cls._instances[cls]

# Define a class 'Settings' using the SingletonMeta metaclass
class Settings(metaclass=SingletonMeta):
    # Constructor to initialize settings
    def __init__(self, value):
        # Set a value attribute
        self.value = value

# Create two Settings instances with different values
s1 = Settings("Config-A")
s2 = Settings("Config-B")
# Print values to show both references point to the same instance
print(f"s1 value: {s1.value}")
print(f"s2 value: {s2.value}")