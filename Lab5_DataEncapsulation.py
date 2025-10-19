# Lab5_DataEncapsulation.py
# Title: Data Encapsulation
# Purpose: Demonstrate encapsulation by using private attributes in a Python class.
# Detailed comments are included for each line.

# Define a class 'BankAccount' with encapsulated data
class BankAccount:
    # Constructor to initialize balance as a private attribute
    def __init__(self, initial_balance):
        # Private attribute for balance, indicated by double underscores
        self.__balance = initial_balance

    # Method to deposit money into the account
    def deposit(self, amount):
        # Add the deposit amount to the balance
        self.__balance += amount
        # Print updated balance
        print(f"Deposited: {amount}, New Balance: {self.__balance}")

    # Method to withdraw money from the account
    def withdraw(self, amount):
        # Check if there is enough balance
        if amount <= self.__balance:
            # Subtract the withdrawal amount from the balance
            self.__balance -= amount
            # Print updated balance
            print(f"Withdrawn: {amount}, New Balance: {self.__balance}")
        else:
            # Print insufficient funds message
            print("Insufficient balance!")

# Instantiate a BankAccount with an initial balance of 1000
account = BankAccount(1000)
# Deposit money into the account
account.deposit(200)
# Withdraw money from the account
account.withdraw(500)