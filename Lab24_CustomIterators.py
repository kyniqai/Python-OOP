# Lab24_CustomIterators.py
# Title: Custom Iterators
# Purpose: Demonstrate how to implement a custom iterator using __iter__ and __next__.
# Detailed comments explain each step of creating an iterator.

# Define a custom iterator class 'Countdown'
class Countdown:
    # Constructor to initialize the countdown start value
    def __init__(self, start):
        # Set the initial count value
        self.current = start

    # __iter__ returns the iterator object itself
    def __iter__(self):
        # Return self as the iterator instance
        return self

    # __next__ returns the next item in the iteration
    def __next__(self):
        # If count reaches zero or below, stop iteration
        if self.current <= 0:
            # Raise StopIteration to end the iteration
            raise StopIteration
        # Save current value
        temp = self.current
        # Decrement the count
        self.current -= 1
        # Return the current countdown value
        return temp

# Create an instance of Countdown starting at 5
countdown = Countdown(5)
# Iterate using a for loop which invokes __iter__ and __next__
for number in countdown:
    # Print each number in the countdown
    print(number)