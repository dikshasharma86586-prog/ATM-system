"""
Account Management Module
Handles account operations and balance management
"""
from backend.transaction import TransactionHistory


class Account:
    """Represents a bank account"""
    
    def __init__(self, account_holder, initial_balance=0.0):
        """
        Initialize an account
        
        Args:
            account_holder (str): Name of account holder
            initial_balance (float): Starting balance (default 0)
        """
        self.account_holder = account_holder
        self.balance = initial_balance
        self.transaction_history = TransactionHistory()
        
        # Add initial balance as a transaction if it's not zero
        if initial_balance > 0:
            self.transaction_history.add_transaction("Initial Balance", initial_balance)
    
    def get_balance(self):
        """Return current account balance"""
        return self.balance
    
    def deposit(self, amount):
        """
        Deposit money into account
        
        Args:
            amount (float): Amount to deposit
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount <= 0:
            return False
        
        self.balance += amount
        self.transaction_history.add_transaction("Deposit", amount)
        return True
    
    def withdraw(self, amount):
        """
        Withdraw money from account
        
        Args:
            amount (float): Amount to withdraw
            
        Returns:
            bool: True if successful, False otherwise
        """
        if amount <= 0:
            return False
        
        if amount > self.balance:
            return False
        
        self.balance -= amount
        self.transaction_history.add_transaction("Withdrawal", amount)
        return True
    
    def get_transaction_history(self):
        """Return transaction history object"""
        return self.transaction_history
    
    def get_account_info(self):
        """Return account information as dictionary"""
        return {
            'account_holder': self.account_holder,
            'balance': self.balance,
            'transactions': len(self.transaction_history.get_all_transactions())
        }
