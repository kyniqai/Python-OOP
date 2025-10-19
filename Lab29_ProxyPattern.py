# Lab29_ProxyPattern.py
# Title: Proxy Pattern
# Purpose: Demonstrate the Proxy design pattern by controlling access to an object.
# All lines are commented to explain each part of the proxy implementation.

# Define a class 'RealSubject' which performs an operation
class RealSubject:
    # Method that performs an operation
    def request(self):
        # Print a message indicating an operation performed by the real subject
        print("RealSubject: Handling request.")

# Define a Proxy class that controls access to RealSubject
class Proxy:
    # Constructor to initialize the proxy with a RealSubject instance
    def __init__(self, real_subject):
        # Save the real subject instance
        self._real_subject = real_subject

    # Provide a request method that delegates to the real subject
    def request(self):
        # Additional behavior before forwarding the request
        print("Proxy: Checking access prior to firing a real request.")
        # Forward the request to the real subject
        self._real_subject.request()
        # Additional behavior after the request
        print("Proxy: Logging the time of request.")

# Create an instance of RealSubject
real_subject = RealSubject()
# Create a Proxy passing the real subject
proxy = Proxy(real_subject)
# Call the request method on the proxy, which controls access to the actual method
proxy.request()