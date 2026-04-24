"""
ATM Web System - Flask Backend
Main application file that serves both frontend and backend API endpoints
"""

from flask import Flask, render_template, request, jsonify
from datetime import datetime
import json
import os

app = Flask(__name__, template_folder='templates', static_folder='static')

# In-memory database for accounts
ACCOUNTS_DB = {
    "1001": {
        "holder": "John Doe",
        "balance": 5000.00,
        "pin": "1234",
        "transactions": [
            {"type": "Initial Balance", "amount": 5000.00, "timestamp": "2026-04-24 00:00:00"}
        ]
    },
    "1002": {
        "holder": "Jane Smith",
        "balance": 3000.00,
        "pin": "5678",
        "transactions": [
            {"type": "Initial Balance", "amount": 3000.00, "timestamp": "2026-04-24 00:00:00"}
        ]
    }
}

# Session management
current_session = {}


# ===========================
# FRONTEND ROUTES
# ===========================

@app.route('/')
def index():
    """Serve the main login page"""
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    """Serve the dashboard page"""
    return render_template('dashboard.html')


# ===========================
# BACKEND API ENDPOINTS
# ===========================

@app.route('/api/login', methods=['POST'])
def login():
    """
    API endpoint for user login
    Expects: {"account_id": "1001", "pin": "1234"}
    """
    try:
        data = request.json
        account_id = data.get('account_id')
        pin = data.get('pin')
        
        if not account_id or not pin:
            return jsonify({'success': False, 'message': 'Account ID and PIN required'}), 400
        
        # Check if account exists
        if account_id not in ACCOUNTS_DB:
            return jsonify({'success': False, 'message': 'Account not found'}), 404
        
        account = ACCOUNTS_DB[account_id]
        
        # Verify PIN
        if account['pin'] != pin:
            return jsonify({'success': False, 'message': 'Incorrect PIN'}), 401
        
        # Create session
        current_session['account_id'] = account_id
        current_session['holder'] = account['holder']
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'account_id': account_id,
            'holder': account['holder']
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/logout', methods=['POST'])
def logout():
    """Logout the current user"""
    current_session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'}), 200


@app.route('/api/balance', methods=['GET'])
def get_balance():
    """
    Get current account balance
    Requires active session
    """
    try:
        if 'account_id' not in current_session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        account_id = current_session['account_id']
        account = ACCOUNTS_DB[account_id]
        balance = account['balance']
        
        # Add transaction
        account['transactions'].append({
            'type': 'Balance Check',
            'amount': 0,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        return jsonify({
            'success': True,
            'balance': round(balance, 2),
            'account_holder': account['holder']
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/deposit', methods=['POST'])
def deposit():
    """
    Deposit money into account
    Expects: {"amount": 500}
    """
    try:
        if 'account_id' not in current_session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        data = request.json
        amount = float(data.get('amount', 0))
        
        # Validation
        if amount <= 0:
            return jsonify({'success': False, 'message': 'Amount must be greater than 0'}), 400
        
        account_id = current_session['account_id']
        account = ACCOUNTS_DB[account_id]
        
        # Process deposit
        account['balance'] += amount
        account['transactions'].append({
            'type': 'Deposit',
            'amount': amount,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        return jsonify({
            'success': True,
            'message': f'Successfully deposited ${amount:.2f}',
            'new_balance': round(account['balance'], 2)
        }), 200
    
    except ValueError:
        return jsonify({'success': False, 'message': 'Invalid amount'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/withdraw', methods=['POST'])
def withdraw():
    """
    Withdraw money from account
    Expects: {"amount": 300}
    """
    try:
        if 'account_id' not in current_session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        data = request.json
        amount = float(data.get('amount', 0))
        
        # Validation
        if amount <= 0:
            return jsonify({'success': False, 'message': 'Amount must be greater than 0'}), 400
        
        account_id = current_session['account_id']
        account = ACCOUNTS_DB[account_id]
        
        # Check balance
        if amount > account['balance']:
            return jsonify({
                'success': False,
                'message': f'Insufficient balance. Available: ${account["balance"]:.2f}'
            }), 400
        
        # Process withdrawal
        account['balance'] -= amount
        account['transactions'].append({
            'type': 'Withdrawal',
            'amount': amount,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        
        return jsonify({
            'success': True,
            'message': f'Successfully withdrawn ${amount:.2f}',
            'new_balance': round(account['balance'], 2)
        }), 200
    
    except ValueError:
        return jsonify({'success': False, 'message': 'Invalid amount'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/statement', methods=['GET'])
def get_statement():
    """Get transaction statement"""
    try:
        if 'account_id' not in current_session:
            return jsonify({'success': False, 'message': 'Not logged in'}), 401
        
        account_id = current_session['account_id']
        account = ACCOUNTS_DB[account_id]
        transactions = account['transactions']
        
        return jsonify({
            'success': True,
            'account_holder': account['holder'],
            'current_balance': round(account['balance'], 2),
            'transactions': transactions,
            'transaction_count': len(transactions)
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/session', methods=['GET'])
def get_session():
    """Get current session info"""
    if 'account_id' in current_session:
        return jsonify({
            'logged_in': True,
            'account_id': current_session['account_id'],
            'holder': current_session['holder']
        }), 200
    else:
        return jsonify({'logged_in': False}), 200


# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'success': False, 'message': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'success': False, 'message': 'Internal server error'}), 500


if __name__ == '__main__':
    # Run Flask development server
    print("\n" + "="*60)
    print(" ATM Web System - Backend Server Starting")
    print("="*60)
    print("\nAvailable Accounts for Testing:")
    print("  Account 1: ID=1001, PIN=1234 (John Doe, $5000.00)")
    print("  Account 2: ID=1002, PIN=5678 (Jane Smith, $3000.00)")
    print("\nServer running at: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(debug=True, host='localhost', port=5000)
