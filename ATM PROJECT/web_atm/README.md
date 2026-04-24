# ATM Web System - Complete Frontend & Backend

## Project Overview

A modern web-based ATM (Automated Teller Machine) simulation system with integrated frontend and backend. Built with Flask (backend) and vanilla HTML/CSS/JavaScript (frontend).

## Features

✅ **User Login** - Secure account access with PIN verification
✅ **Check Balance** - Real-time account balance display
✅ **Deposit Money** - Add funds to your account
✅ **Withdraw Money** - Withdraw with balance validation
✅ **Transaction Statement** - Complete transaction history with timestamps
✅ **Responsive Design** - Works on desktop, tablet, and mobile
✅ **Beautiful UI** - Modern gradient design with smooth animations
✅ **Session Management** - Secure user sessions
✅ **RESTful API** - Well-structured backend API

## Project Structure

```
web_atm/
├── app.py                      # Flask backend application
├── requirements.txt            # Python dependencies
├── templates/                  # HTML templates
│   ├── index.html             # Login page
│   └── dashboard.html         # Dashboard page
├── static/                    # Static files
│   ├── css/
│   │   └── style.css          # Global styles
│   └── js/
│       ├── login.js           # Login page logic
│       └── dashboard.js       # Dashboard logic
└── README.md                  # This file
```

## Architecture

### Backend (Flask - Python)
- **API Endpoints**: RESTful endpoints for all operations
- **Session Management**: User authentication and session handling
- **In-Memory Database**: Simulated database with sample accounts
- **Error Handling**: Comprehensive error handling with JSON responses

### Frontend (HTML/CSS/JavaScript)
- **Responsive UI**: Mobile-first responsive design
- **Single Page Application**: Smooth navigation without page reloads
- **API Integration**: Clean async/await API calls
- **Form Validation**: Client-side input validation

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Step 1: Install Dependencies

Navigate to the web_atm directory:
```bash
cd web_atm
pip install -r requirements.txt
```

### Step 2: Run the Server

```bash
python app.py
```

You should see:
```
============================================================
 ATM Web System - Backend Server Starting
============================================================

Available Accounts for Testing:
  Account 1: ID=1001, PIN=1234 (John Doe, $5000.00)
  Account 2: ID=1002, PIN=5678 (Jane Smith, $3000.00)

Server running at: http://localhost:5000
============================================================
```

### Step 3: Access the Application

Open your browser and go to:
```
http://localhost:5000
```

## Demo Accounts

For testing the application, use these pre-created accounts:

| Account ID | PIN  | Account Holder | Initial Balance |
|-----------|------|-----------------|-----------------|
| 1001      | 1234 | John Doe        | $5,000.00       |
| 1002      | 5678 | Jane Smith      | $3,000.00       |

## API Endpoints

### Authentication
- **POST /api/login** - User login
  ```json
  Request: {"account_id": "1001", "pin": "1234"}
  Response: {"success": true, "account_id": "1001", "holder": "John Doe"}
  ```

- **POST /api/logout** - User logout
  ```json
  Response: {"success": true, "message": "Logged out successfully"}
  ```

### Account Operations
- **GET /api/balance** - Get current balance
  ```json
  Response: {"success": true, "balance": 5000.00, "account_holder": "John Doe"}
  ```

- **POST /api/deposit** - Deposit money
  ```json
  Request: {"amount": 500}
  Response: {"success": true, "message": "Successfully deposited $500.00", "new_balance": 5500.00}
  ```

- **POST /api/withdraw** - Withdraw money
  ```json
  Request: {"amount": 300}
  Response: {"success": true, "message": "Successfully withdrawn $300.00", "new_balance": 5200.00}
  ```

### Transaction History
- **GET /api/statement** - Get transaction statement
  ```json
  Response: {
    "success": true,
    "account_holder": "John Doe",
    "current_balance": 5200.00,
    "transactions": [
      {"type": "Initial Balance", "amount": 5000.00, "timestamp": "2026-04-24 00:00:00"},
      {"type": "Deposit", "amount": 500.00, "timestamp": "2026-04-24 10:30:00"},
      {"type": "Withdrawal", "amount": 300.00, "timestamp": "2026-04-24 10:35:00"}
    ],
    "transaction_count": 3
  }
  ```

### Session Info
- **GET /api/session** - Check current session
  ```json
  Response: {"logged_in": true, "account_id": "1001", "holder": "John Doe"}
  ```

## Usage Example

### 1. Login
- Open http://localhost:5000
- Enter Account ID: 1001
- Enter PIN: 1234
- Click Login

### 2. Dashboard Features
- **Check Balance**: Click "Check Balance" to see current amount
- **Deposit**: Enter amount and submit to add funds
- **Withdraw**: Enter amount and submit to withdraw (with balance check)
- **Statement**: View all transactions with timestamps

### 3. Logout
- Click "Logout" button in top-right corner
- You'll be returned to the login page

## Frontend Features

### Responsive Design
- Desktop: Full sidebar navigation with main content area
- Tablet: Optimized layout with flexible sidebar
- Mobile: Hamburger menu style sidebar with vertical layout

### User Experience
- Smooth animations and transitions
- Real-time balance updates
- Clear success/error messages
- Form validation with helpful feedback
- Loading states for better UX

### Security Features
- Session-based authentication
- PIN verification
- Client-side input validation
- Secure balance checks

## Backend Features

### API Security
- Session validation on all endpoints
- Input validation for all parameters
- Error handling with appropriate HTTP status codes
- JSON response format for all endpoints

### Data Management
- Transaction history tracking with timestamps
- Balance validation for withdrawals
- Automatic transaction logging

## Technology Stack

### Backend
- **Framework**: Flask 2.3.0
- **Language**: Python 3.7+
- **Database**: In-memory (easily extendable to persistent storage)

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styles with flexbox and gradients
- **JavaScript (ES6+)**: Async/await, fetch API, event delegation

## Future Enhancements

- [ ] Database persistence (SQLite/PostgreSQL)
- [ ] User authentication with bcrypt password hashing
- [ ] Account creation and management
- [ ] Transaction filtering and search
- [ ] Download statement as PDF/CSV
- [ ] Transfer between accounts
- [ ] Recurring transactions
- [ ] Interest calculation
- [ ] Mobile app version
- [ ] Two-factor authentication

## Deployment

### Local Deployment
```bash
python app.py
```

### Production Deployment (using Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker Deployment
Create a Dockerfile:
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "app.py"]
```

Build and run:
```bash
docker build -t atm-web .
docker run -p 5000:5000 atm-web
```

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, modify app.py:
```python
app.run(debug=True, host='localhost', port=5001)
```

### Module Not Found
Install Flask:
```bash
pip install Flask==2.3.0
```

### CORS Issues
If accessing from different domain, add CORS:
```bash
pip install flask-cors
```

## File Descriptions

### Backend Files
- **app.py**: Main Flask application with all API endpoints and business logic

### Frontend Files
- **index.html**: Login page template
- **dashboard.html**: Main dashboard template with all sections
- **style.css**: Global styles for all pages (1000+ lines of CSS)
- **login.js**: Login page JavaScript functionality
- **dashboard.js**: Dashboard JavaScript with API integration

## Contributing

To extend this project:

1. Add new API endpoints in `app.py`
2. Create new templates in `templates/`
3. Add corresponding JavaScript in `static/js/`
4. Style new components in `static/css/style.css`

## Version History

- **v1.0** (April 2026): Initial release
  - Login system
  - Balance check
  - Deposits and withdrawals
  - Transaction statement
  - Responsive design

## License

This project is free to use for educational purposes.

## Author Notes

This is a comprehensive demonstration of:
- Full-stack web development (frontend + backend)
- RESTful API design
- Modern JavaScript (async/await, fetch API)
- Responsive web design
- User session management
- Clean code principles

---

**Status**: Production Ready ✅
**Last Updated**: April 24, 2026
