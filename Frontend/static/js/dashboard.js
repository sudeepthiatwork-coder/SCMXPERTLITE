document.addEventListener('DOMContentLoaded', function() {
    // --- SIMULATION: In a real app, this role comes from the login API response. ---
    // Change 'admin' to 'user' to test the user view.
    const userRole = 'admin'; 
    // const userRole = 'user'; 
    // -----------------------------------------------------------------------------

    const isAdmin = userRole === 'admin';
    const adminElements = document.querySelectorAll('.admin-only');
    const userElements = document.querySelectorAll('.user-only');
    const welcomeMessage = document.querySelector('.welcome-message');

    // 1. Hide/Show Role-Specific Elements
    if (isAdmin) {
        // Admin logs in: ensure all admin elements are visible
        adminElements.forEach(el => el.style.display = 'flex'); // Use flex for list items/buttons
        userElements.forEach(el => el.style.display = 'none');
        welcomeMessage.innerHTML = 'Hi **Admin Name**, Welcome to SCMXPertlite';
    } else {
        // User logs in: hide admin-specific elements
        adminElements.forEach(el => el.style.display = 'none');
        // Ensure user-only elements are visible
        userElements.forEach(el => el.style.display = 'flex');
        welcomeMessage.innerHTML = 'Hi **User Name**, Welcome to SCMXPertlite';
        
        // If you were to use a single HTML file for both:
        // document.querySelector('.action-card.device-data-monitoring').style.display = 'none';
        // document.querySelector('.dashboard-grid').style.gridTemplateColumns = '1fr 1fr'; // Adjust layout
    }

    // 3. Logout Functionality (Basic)
    document.getElementById('logoutBtn').addEventListener('click', function(e) {
        // e.preventDefault();
        // In real app: Clear localStorage (token, user info)
        // window.location.href = 'login.html';
        console.log('Logging out...');
    });
});