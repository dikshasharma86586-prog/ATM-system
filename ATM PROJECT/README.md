# ATM Simulation Project

## Project Overview

A comprehensive ATM (Automated Teller Machine) simulation system built with Python following proper package architecture principles. The application provides essential banking functionalities with clear separation between frontend (UI) and backend (business logic).

## Features

✅ **Display Balance** - Check your current account balance
✅ **Deposit Money** - Add funds to your account
✅ **Withdraw Money** - Withdraw funds from your account with balance validation
✅ **Transaction Statement** - View complete transaction history with timestamps
✅ **Infinite Menu Loop** - Continuous menu-driven interface
✅ **Error Handling** - Comprehensive input validation and error messages

## Project Structure

```
ATM PROJECT/
├── main.py                 # Entry point of the application
├── backend/                # Business logic layer
│   ├── __init__.py
│   ├── account.py          # Account class and operations
│   ├── transaction.py      # Transaction and history management
│   └── database.py         # Simulated database
├── frontend/               # User interface layer
│   ├── __init__.py
│   ├── ui.py              # ATM interface and menu system
└── README.md              # Project documentation
```

## Architecture

### Package Architecture
The project follows the standard MVC-like architecture:

- **Backend (Models & Logic)**: Contains all business logic
  - `account.py`: Account management and balance operations
  - `transaction.py`: Transaction tracking and history
  - `database.py`: Data persistence layer

- **Frontend (View & Controller)**: Handles user interaction
  - `ui.py`: User interface, menu display, and input handling

- **Main**: Orchestrates the application
  - `main.py`: Initializes system and starts the menu loop

### Design Principles

1. **Separation of Concerns**: Business logic is separate from UI
2. **Reusability**: Backend modules can be used by different frontends
3. **Maintainability**: Clear structure makes code easy to understand and modify
4. **Extensibility**: Easy to add new features or change the interface

## Sample Account

For testing purposes, a sample account is pre-created:

- **Account Holder**: John Doe
- **Account ID**: 1001
- **Initial Balance**: $5000.00

## How to Run

### Prerequisites
- Python 3.6 or higher

### Running the Application

```bash
python main.py
```

The program will:
1. Initialize the database
2. Load the sample account
3. Display the ATM menu
4. Continuously process user selections until exit

## Menu Options

```
1. Display Balance      - View your current account balance
2. Deposit Money       - Add funds to your account
3. Withdraw Money      - Withdraw funds from your account
4. View Statement      - View all transactions with timestamps
5. Exit                - Exit the ATM system
```

## Transaction Features

- **Automatic Logging**: Every transaction is automatically recorded
- **Timestamp Recording**: Each transaction includes date and time
- **Transaction Types**:
  - Initial Balance
  - Deposit
  - Withdrawal
  - Balance Check (informational)

## Example Usage

```
Select an option (1-5): 1
→ Shows current balance: $5000.00

Select an option (1-5): 2
→ Prompts to enter deposit amount
→ Deposit $500.00
→ New Balance: $5500.00

Select an option (1-5): 3
→ Prompts to enter withdrawal amount
→ Withdraw $200.00
→ New Balance: $5300.00

Select an option (1-5): 4
→ Displays all transactions with timestamps
→ Shows complete transaction history

Select an option (1-5): 5
→ Shows final balance and exits
```

## Error Handling

The system includes comprehensive error handling:
- Invalid menu selections
- Non-numeric input for amounts
- Negative or zero amounts
- Insufficient balance for withdrawals
- Clear error messages to guide users

## Future Enhancements

Possible improvements:
- PIN/Password authentication
- Multiple accounts support with login system
- Interest calculation
- Recurring transactions
- Transaction filtering by date range
- Account transfer functionality
- CSV/PDF statement export
- Database persistence (JSON/SQL)

## Author Notes

This project demonstrates:
- Clean code principles
- Proper module organization
- Object-oriented programming
- Input validation
- User-friendly interface design

---

**Version**: 1.0  
**Date**: April 2026  
**Status**: Ready for Production
