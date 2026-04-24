"""
Transaction Management Module
Handles transaction history and logging
"""
from datetime import datetime


class Transaction:
    """Represents a single transaction"""
    
    def __init__(self, transaction_type, amount):
        """
        Initialize a transaction
        
        Args:
            transaction_type (str): Type of transaction ('Deposit', 'Withdrawal', 'Balance Check')
            amount (float): Transaction amount
        """
        self.transaction_type = transaction_type
        self.amount = amount
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def get_transaction_details(self):
        """Return transaction details as a dictionary"""
        return {
            'type': self.transaction_type,
            'amount': self.amount,
            'timestamp': self.timestamp
        }
    
    def __str__(self):
        """String representation of transaction"""
        return f"[{self.timestamp}] {self.transaction_type}: ${self.amount:.2f}"


class TransactionHistory:
    """Manages transaction history"""
    
    def __init__(self):
        """Initialize empty transaction history"""
        self.transactions = []
    
    def add_transaction(self, transaction_type, amount):
        """
        Add a new transaction to history
        
        Args:
            transaction_type (str): Type of transaction
            amount (float): Transaction amount
        """
        transaction = Transaction(transaction_type, amount)
        self.transactions.append(transaction)
    
    def get_all_transactions(self):
        """Return all transactions"""
        return self.transactions
    
    def get_transaction_count(self):
        """Return total number of transactions"""
        return len(self.transactions)
    
    def print_statement(self):
        """Print formatted statement of all transactions"""
        if not self.transactions:
            return "No transactions available."
        
        statement = "\n" + "=" * 60
        statement += "\nTRANSACTION STATEMENT"
        statement += "\n" + "=" * 60 + "\n"
        
        for idx, transaction in enumerate(self.transactions, 1):
            statement += f"{idx}. {transaction}\n"
        
        statement += "=" * 60 + "\n"
        return statement
