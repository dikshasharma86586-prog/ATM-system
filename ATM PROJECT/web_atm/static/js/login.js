// =============================================
// Login Page JavaScript
// =============================================

document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    const messageBox = document.getElementById('messageBox');

    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        const accountId = document.getElementById('accountId').value.trim();
        const pin = document.getElementById('pin').value.trim();

        // Validate inputs
        if (!accountId || !pin) {
            showMessage(messageBox, 'Please fill in all fields', 'error');
            return;
        }

        try {
            // Send login request to backend
            const response = await fetch('/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    account_id: accountId,
                    pin: pin
                })
            });

            const data = await response.json();

            if (data.success) {
                // Store session info
                sessionStorage.setItem('account_id', data.account_id);
                sessionStorage.setItem('holder', data.holder);

                showMessage(messageBox, data.message, 'success');
                
                // Redirect to dashboard after 1 second
                setTimeout(() => {
                    window.location.href = '/dashboard';
                }, 1000);
            } else {
                showMessage(messageBox, data.message, 'error');
            }
        } catch (error) {
            showMessage(messageBox, 'Network error. Please try again.', 'error');
            console.error('Error:', error);
        }
    });
});

// Helper function to display messages
function showMessage(element, message, type) {
    element.textContent = message;
    element.className = `message-box ${type}`;
    
    // Auto-hide after 5 seconds if error
    if (type === 'error') {
        setTimeout(() => {
            element.classList.add('hidden');
        }, 5000);
    }
}
