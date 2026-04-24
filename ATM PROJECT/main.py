"""
ATM Simulation System
Main Entry Point

This is the entry point for the ATM simulation application.
It initializes the database and starts the ATM system.
"""

from backend.database import Database
from frontend.ui import ATMSystem


def main():
    """Main function - Entry point of the application"""
    
    # Initialize database
    database = Database()
    
    # Get sample account (Account ID: 1001)
    account = database.get_account("1001")
    
    if account is None:
        print("Error: Account not found!")
        return
    
    # Create and run ATM system
    atm_system = ATMSystem(account)
    atm_system.run()


if __name__ == "__main__":
    main()
