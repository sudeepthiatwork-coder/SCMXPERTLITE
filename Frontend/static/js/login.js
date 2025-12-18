document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('loginForm');
    const emailInput = document.getElementById('email');
    const passwordInput = document.getElementById('password');
    const passwordToggle = document.querySelector('.password-toggle');

    // --- Basic Frontend Validation & Submission ---
    form.addEventListener('submit', function (event) {
        event.preventDefault(); // Prevent default form submission

        let isValid = true;

        // Simple Email Check
        if (!emailInput.value || !emailInput.value.includes('@')) {
            document.getElementById('emailError').textContent = 'Please enter a valid email address.';
            isValid = false;
        } else {
            document.getElementById('emailError').textContent = '';
        }

        // Simple Password Check
        if (passwordInput.value.length < 6) {
            document.getElementById('passwordError').textContent = 'Password must be at least 6 characters.';
            isValid = false;
        } else {
            document.getElementById('passwordError').textContent = '';
        }
        
        if (isValid) {
            // --- BACKEND INTEGRATION POINT (Phase 2) ---
            // When we connect the backend, we will replace the alert below 
            // with a fetch() call to your login endpoint.
            
            const credentials = {
                email: emailInput.value,
                password: passwordInput.value
            };

            console.log('Attempting to log in with:', credentials);
            
            // Temporary Success Message
            alert('Login successful! (Simulated)');
            
            // In the real application, after a successful API call:
            // 1. Store the Auth Token (e.g., localStorage.setItem('authToken', token);)
            // 2. Redirect to the appropriate dashboard (Admin or User)
            // window.location.href = 'dashboard-admin.html'; 
            // window.location.href = 'dashboard-user.html'; 
        }
    });

    // --- Password Visibility Toggle ---
    passwordToggle.addEventListener('click', function () {
        if (passwordInput.type === 'password') {
            passwordInput.type = 'text';
            this.querySelector('i').classList.remove('fa-eye-slash');
            this.querySelector('i').classList.add('fa-eye');
        } else {
            passwordInput.type = 'password';
            this.querySelector('i').classList.remove('fa-eye');
            this.querySelector('i').classList.add('fa-eye-slash');
        }
    });
});