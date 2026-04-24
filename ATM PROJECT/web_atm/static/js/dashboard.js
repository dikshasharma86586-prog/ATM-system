// =============================================
// Dashboard Page JavaScript
// =============================================

let currentUser = {
    accountId: '',
    holder: ''
};

document.addEventListener('DOMContentLoaded', async () => {
    // Check if user is logged in
    await checkSession();

    // Setup event listeners
    setupMenuItems();
    setupFormHandlers();
    setupLogout();

    // Load initial balance
    loadBalance();
});

// ===========================
// SESSION MANAGEMENT
// ===========================

async function checkSession() {
    try {
        const response = await fetch('/api/session');
        const data = await response.json();

        if (data.logged_in) {
            currentUser.accountId = data.account_id;
            currentUser.holder = data.holder;
            document.getElementById('userGreeting').textContent = `Welcome, ${data.holder}`;
        } else {
            // Redirect to login if not logged in
            window.location.href = '/';
        }
    } catch (error) {
        console.error('Error checking session:', error);
        window.location.href = '/';
    }
}

function setupLogout() {
    document.getElementById('logoutBtn').addEventListener('click', async () => {
        try {
            await fetch('/api/logout', { method: 'POST' });
            window.location.href = '/';
        } catch (error) {
            console.error('Logout error:', error);
        }
    });
}

// ===========================
// MENU NAVIGATION
// ===========================

function setupMenuItems() {
    const menuItems = document.querySelectorAll('.menu-item');

    menuItems.forEach(item => {
        item.addEventListener('click', () => {
            const action = item.getAttribute('data-action');
            
            // Update active menu item
            menuItems.forEach(m => m.classList.remove('active'));
            item.classList.add('active');

            // Show corresponding section
            showSection(action);

            // Load data if needed
            if (action === 'balance') {
                loadBalance();
            } else if (action === 'statement') {
                loadStatement();
            }
        });
    });
}

function showSection(action) {
    // Hide all sections
    const sections = document.querySelectorAll('.content-section');
    sections.forEach(section => section.classList.remove('active'));

    // Show selected section
    const sectionId = `${action}Section`;
    const section = document.getElementById(sectionId);
    if (section) {
        section.classList.add('active');
    }
}

// ===========================
// BALANCE OPERATIONS
// ===========================

async function loadBalance() {
    try {
        const response = await fetch('/api/balance');
        const data = await response.json();

        if (data.success) {
            document.getElementById('balanceAmount').textContent = `$${data.balance.toFixed(2)}`;
        } else {
            showError('Could not load balance');
        }
    } catch (error) {
        console.error('Error loading balance:', error);
        showError('Error loading balance');
    }
}

// ===========================
// TRANSACTION OPERATIONS
// ===========================

function setupFormHandlers() {
    // Deposit form
    document.getElementById('depositForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await performTransaction('deposit', 'depositAmount', 'depositMessage');
    });

    // Withdraw form
    document.getElementById('withdrawForm').addEventListener('submit', async (e) => {
        e.preventDefault();
        await performTransaction('withdraw', 'withdrawAmount', 'withdrawMessage');
    });

    // Refresh balance button
    document.getElementById('refreshBalanceBtn').addEventListener('click', loadBalance);
}

async function performTransaction(type, amountInputId, messageBoxId) {
    const amount = parseFloat(document.getElementById(amountInputId).value);
    const messageBox = document.getElementById(messageBoxId);

    // Validate amount
    if (isNaN(amount) || amount <= 0) {
        showMessageBox(messageBox, 'Please enter a valid amount', 'error');
        return;
    }

    try {
        const response = await fetch(`/api/${type}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ amount: amount })
        });

        const data = await response.json();

        if (data.success) {
            showMessageBox(messageBox, data.message, 'success');
            
            // Clear input
            document.getElementById(amountInputId).value = '';
            
            // Update balance
            document.getElementById('balanceAmount').textContent = `$${data.new_balance.toFixed(2)}`;
            
            // Auto-hide message after 3 seconds
            setTimeout(() => {
                messageBox.classList.add('hidden');
            }, 3000);
        } else {
            showMessageBox(messageBox, data.message, 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessageBox(messageBox, 'Transaction failed. Please try again.', 'error');
    }
}

// ===========================
// STATEMENT OPERATIONS
// ===========================

async function loadStatement() {
    try {
        const response = await fetch('/api/statement');
        const data = await response.json();

        if (data.success) {
            displayStatement(data);
        } else {
            document.getElementById('statementContent').innerHTML = 
                `<p class="text-center">Could not load statement</p>`;
        }
    } catch (error) {
        console.error('Error loading statement:', error);
        document.getElementById('statementContent').innerHTML = 
            `<p class="text-center">Error loading statement</p>`;
    }
}

function displayStatement(data) {
    let html = `
        <div class="statement-header">
            <div>Account Holder: ${data.account_holder}</div>
            <div>Current Balance: $${data.current_balance.toFixed(2)}</div>
            <div>Total Transactions: ${data.transaction_count}</div>
        </div>
    `;

    if (data.transactions && data.transactions.length > 0) {
        html += `
            <table class="statement-table">
                <thead>
                    <tr>
                        <th>#</th>
                        <th>Date & Time</th>
                        <th>Transaction Type</th>
                        <th>Amount</th>
                    </tr>
                </thead>
                <tbody>
        `;

        data.transactions.forEach((transaction, index) => {
            html += `
                <tr>
                    <td>${index + 1}</td>
                    <td>${transaction.timestamp}</td>
                    <td>${transaction.type}</td>
                    <td>$${transaction.amount.toFixed(2)}</td>
                </tr>
            `;
        });

        html += `
                </tbody>
            </table>
        `;
    } else {
        html += `<p class="text-center">No transactions available</p>`;
    }

    document.getElementById('statementContent').innerHTML = html;
}

// ===========================
// UTILITY FUNCTIONS
// ===========================

function showMessageBox(element, message, type) {
    element.textContent = message;
    element.className = `message-box ${type}`;
}

function showError(message) {
    console.error(message);
    // Can be extended to show toast notifications
}
