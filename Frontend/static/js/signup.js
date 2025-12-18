document.addEventListener('DOMContentLoaded', function () {
    const form = document.getElementById('signupForm');
    const passwordInput = document.getElementById('password');
    const confirmPasswordInput = document.getElementById('confirmPassword');
    const errorMsg = document.getElementById('passwordMatchError');
    const passwordToggles = document.querySelectorAll('.password-toggle');

    // --- Password Match Validation ---
    form.addEventListener('submit', function (event) {
        // Clear previous error
        errorMsg.textContent = '';
        confirmPasswordInput.classList.remove('input-error');

        // Check if passwords match
        if (passwordInput.value !== confirmPasswordInput.value) {
            event.preventDefault(); // Stop form submission
            errorMsg.textContent = 'Passwords do not match.';
            confirmPasswordInput.focus();
            // You can add a visual cue (e.g., a red border)
            confirmPasswordInput.classList.add('input-error');
        } else {
            // If validation passes, you would typically send data to a backend API here.
            // For now, let's log the success and prevent default action for demonstration.
            // In a real app, remove event.preventDefault() for successful submission.
            event.preventDefault(); 
            alert('Sign Up Successful! (Pretending to submit data...)');
            // window.location.href = 'login.html'; // Redirect user after successful signup
        }
    });

    // Add immediate feedback on password match change
    confirmPasswordInput.addEventListener('input', function() {
        if (passwordInput.value !== confirmPasswordInput.value) {
            errorMsg.textContent = 'Passwords do not match.';
        } else {
            errorMsg.textContent = '';
        }
    });

    // --- Password Visibility Toggle ---
    passwordToggles.forEach(toggle => {
        toggle.addEventListener('click', function () {
            const input = this.previousElementSibling; // The input field is the previous sibling
            
            if (input.type === 'password') {
                input.type = 'text';
                this.querySelector('i').classList.remove('fa-eye-slash');
                this.querySelector('i').classList.add('fa-eye');
            } else {
                input.type = 'password';
                this.querySelector('i').classList.remove('fa-eye');
                this.querySelector('i').classList.add('fa-eye-slash');
            }
        });
    });
});