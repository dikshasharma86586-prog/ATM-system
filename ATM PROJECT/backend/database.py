"""
Database Module
Simulated database for account storage
"""
from backend.account import Account


class Database:
    """Simulated database for ATM system"""
    
    def __init__(self):
        """Initialize database with sample account"""
        self.accounts = {}
        self._initialize_sample_accounts()
    
    def _initialize_sample_accounts(self):
        """Create sample accounts for demonstration"""
        # Sample account: John Doe with $5000 initial balance
        sample_account = Account("John Doe", 5000.0)
        self.accounts["1001"] = sample_account
    
    def get_account(self, account_id):
        """
        Retrieve account by ID
        
        Args:
            account_id (str): Account ID
            
        Returns:
            Account object or None if not found
        """
        return self.accounts.get(account_id)
    
    def create_account(self, account_id, account_holder, initial_balance=0.0):
        """
        Create a new account
        
        Args:
            account_id (str): Unique account ID
            account_holder (str): Account holder name
            initial_balance (float): Initial balance
            
        Returns:
            bool: True if created successfully, False if ID exists
        """
        if account_id in self.accounts:
            return False
        
        account = Account(account_holder, initial_balance)
        self.accounts[account_id] = account
        return True
    
    def account_exists(self, account_id):
        """Check if account exists"""
        return account_id in self.accounts
    
    def get_all_accounts(self):
        """Return all accounts"""
        return self.accounts
