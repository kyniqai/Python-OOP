# Lab8_ClassVariables.py
# Title: Class Variables
# Purpose: Demonstrate how to use class variables shared among all instances.
# Every line of code is commented for clarity.

# Define a class 'Counter' with a class variable 'count'
class Counter:
    # A class variable to count number of created instances
    count = 0

    # Constructor increments the class variable each time an instance is created
    def __init__(self):
        # Increase the count by 1
        Counter.count += 1
        # Instance variable to hold the instance id
        self.id = Counter.count

    # Method to display the instance id and current count of instances
    def display(self):
        # Print the instance id and total number of instances created
        print(f"Instance ID: {self.id}, Total count: {Counter.count}")

# Create multiple Counter instances
a = Counter()
b = Counter()
c = Counter()

# Display details for each instance
a.display()
b.display()
c.display()