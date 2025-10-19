# Lab26_PropertyDecorators.py
# Title: Property Decorators (Getter, Setter, Deleter)
# Purpose: Demonstrate the use of property decorators to manage attribute access.
# Comments explain each decorator functionality.

# Define a class 'Product'
class Product:
    # Constructor to initialize a product with a price
    def __init__(self, price):
        # Set a private price attribute
        self.__price = price

    # Getter to return the product price
    @property
    def price(self):
        # Return the private price
        return self.__price

    # Setter to validate and set a new price
    @price.setter
    def price(self, new_price):
        # Check if the new price is a positive value
        if new_price < 0:
            # Print error message for negative price and do not update
            print("Price cannot be negative!")
        else:
            # Set the new price
            self.__price = new_price

    # Deleter to remove the price attribute
    @price.deleter
    def price(self):
        # Delete the price attribute
        del self.__price
        # Print confirmation message
        print("Price attribute deleted.")

# Create a Product instance with initial price
prod = Product(100)
# Access and print price using getter
print(f"Initial Price: {prod.price}")
# Update price using setter
prod.price = 150
print(f"Updated Price: {prod.price}")
# Attempt to set an invalid price
prod.price = -50
# Delete the price attribute using deleter
del prod.price