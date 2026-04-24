"""
User Interface Module
Handles all user interactions and menu display
"""
import os


class ATMInterface:
    """Frontend interface for ATM system"""
    
    def __init__(self, account):
        """
        Initialize ATM interface
        
        Args:
            account: Account object to manage
        """
        self.account = account
    
    def clear_screen(self):
        """Clear console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_banner(self):
        """Display ATM welcome banner"""
        self.clear_screen()
        print("\n" + "=" * 60)
        print(" " * 15 + "WELCOME TO ATM SYSTEM")
        print("=" * 60)
        print(f"Account Holder: {self.account.account_holder}")
        print(f"Account Balance: ${self.account.get_balance():.2f}")
        print("=" * 60 + "\n")
    
    def display_main_menu(self):
        """Display main menu options"""
        print("\nMAIN MENU")
        print("-" * 60)
        print("1. Display Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Transaction Statement")
        print("5. Exit")
        print("-" * 60)
    
    def display_balance(self):
        """Display current account balance"""
        self.display_banner()
        balance = self.account.get_balance()
        print("\n" + "=" * 60)
        print("CURRENT BALANCE")
        print("=" * 60)
        print(f"Your current balance is: ${balance:.2f}")
        print("=" * 60 + "\n")
        input("Press Enter to continue...")
    
    def deposit_money(self):
        """Handle deposit operation"""
        self.display_banner()
        try:
            amount = float(input("Enter amount to deposit ($): "))
            
            if amount <= 0:
                print("\n❌ Invalid amount! Amount must be greater than 0.")
                input("Press Enter to continue...")
                return
            
            if self.account.deposit(amount):
                print(f"\n✓ Successfully deposited ${amount:.2f}")
                print(f"New Balance: ${self.account.get_balance():.2f}")
            else:
                print("\n❌ Deposit failed! Please try again.")
        
        except ValueError:
            print("\n❌ Invalid input! Please enter a valid number.")
        
        input("Press Enter to continue...")
    
    def withdraw_money(self):
        """Handle withdrawal operation"""
        self.display_banner()
        try:
            amount = float(input("Enter amount to withdraw ($): "))
            
            if amount <= 0:
                print("\n❌ Invalid amount! Amount must be greater than 0.")
                input("Press Enter to continue...")
                return
            
            if self.account.withdraw(amount):
                print(f"\n✓ Successfully withdrawn ${amount:.2f}")
                print(f"New Balance: ${self.account.get_balance():.2f}")
            else:
                print("\n❌ Withdrawal failed! Insufficient balance.")
                print(f"Available Balance: ${self.account.get_balance():.2f}")
        
        except ValueError:
            print("\n❌ Invalid input! Please enter a valid number.")
        
        input("Press Enter to continue...")
    
    def view_statement(self):
        """Display transaction statement"""
        self.display_banner()
        transaction_history = self.account.get_transaction_history()
        statement = transaction_history.print_statement()
        print(statement)
        input("Press Enter to continue...")
    
    def display_farewell(self):
        """Display farewell message"""
        self.clear_screen()
        print("\n" + "=" * 60)
        print(" " * 20 + "THANK YOU!")
        print(" " * 10 + "Your final balance: ${:.2f}".format(self.account.get_balance()))
        print(" " * 15 + "GOODBYE & VISIT AGAIN!")
        print("=" * 60 + "\n")


class ATMSystem:
    """Main ATM System controller"""
    
    def __init__(self, account):
        """
        Initialize ATM system
        
        Args:
            account: Account object to manage
        """
        self.interface = ATMInterface(account)
        self.account = account
    
    def run(self):
        """Run the main ATM menu loop"""
        while True:
            self.interface.display_banner()
            self.interface.display_main_menu()
            
            choice = input("Select an option (1-5): ").strip()
            
            if choice == '1':
                self.interface.display_balance()
            
            elif choice == '2':
                self.interface.deposit_money()
            
            elif choice == '3':
                self.interface.withdraw_money()
            
            elif choice == '4':
                self.interface.view_statement()
            
            elif choice == '5':
                self.interface.display_farewell()
                break
            
            else:
                print("\n❌ Invalid option! Please select a valid option (1-5).")
                input("Press Enter to continue...")
