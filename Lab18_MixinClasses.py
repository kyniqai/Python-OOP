# Lab18_MixinClasses.py
# Title: Mixin Classes
# Purpose: Demonstrate how mixin classes can add functionality to other classes.
# Detailed commentary is provided on every line.

# Define a mixin class that provides logging functionality
class LoggerMixin:
    # Method to log messages to the console
    def log(self, message):
        # Print a log message with a prefix
        print(f"[LOG]: {message}")

# Define a base class 'User'
class User:
    # Constructor to initialize user details
    def __init__(self, username):
        # Set the username attribute
        self.username = username

    # Method to display user information
    def display(self):
        # Print the username
        print(f"Username: {self.username}")

# Define a class 'LoggedUser' that inherits from both User and LoggerMixin
class LoggedUser(User, LoggerMixin):
    # Method to simulate a user action and log it
    def perform_action(self, action):
        # Log the action
        self.log(f"User {self.username} performed {action}")

# Create an instance of LoggedUser
user = LoggedUser("john_doe")
# Display the user information
user.display()
# Perform an action and log the details using mixin functionality
user.perform_action("login")