import json
from datetime import datetime

class BankAccount:
    """A simple bank account class."""

# Class variable to be shared by all accounts

total_account = 0

def __init__(self, name, initial_balance=0):
    self.name = name
    self.balance = initial_balance
    self.account_number = self.generate_account_number()
    self.transactions = []
    self.is_active = True

    # Update class variable
    BankAccount.total_account += 1

    # Add initial transaction
    if initial_balance > 0:
        self.add_transaction("Initial deposit", initial_balance)

def generate_account_number(self):
    """Generate a simple account number."""
    import random
    return f"{random.randint(1000, 9999)}-{random.randint(1000, 9999)}"

def add_transaction(self, description, amount):
    """Record a transaction."""
    transaction = {
        "date" : datetime.now().strftime("%Y-%m-%d %%H:%M:%S"),
        "description" : description,
        "amount" : amount,
        "balance_after" : self.balance
    }
    self.transctions.append(transaction)

def deposit(self, amount):
    """Deposit money"""
    if amount <= 0:
        print("Amount must be positive.")
        return False
    
    self.balance += amount
    self.add_transaction(f"Deposit", amount)
    print(f"Deposited ${amount:.2f}")
    return True

def withdraw(self, amount):
    """withdraw money"""
    if amount <= 0:
        print("Amount must be positive.")
        return False
    
    self.balance -= amount
    self.add_transaction(f"Withdrawal", -amount)
    print(f"Withdrew ${amount:.2f}")
    return True

def get_balance(self, limit=5):
    """Get current balance and recent transactions."""
    recent = self.transactions[-limit:] if self.transactions else []
    return recent

def to_dict(self):
    """Convert account details to dictionary for saving."""
    return {
        "name" : self.name,
        "balance" : self.balance,
        "account_number" : self.account_number,
        "transactions" : self.transactions,
        "is_active" : self.is_active
    }

def __str__(self):
    """String representation of the account."""
    return f"Account: {self.name} | Balance: ${self.balance:.2f} | Number: {self.account_number}"