document.addEventListener('DOMContentLoaded', function() {
    const urlParams = new URLSearchParams(window.location.search);
    const viewType = urlParams.get('view'); // 'my' or 'all'
    const pageTitle = document.getElementById('pageTitle');
    
    // Set Page Title based on the URL parameter
    if (viewType === 'my') {
        pageTitle.textContent = 'My Shipments';
        document.title = 'SCMXPertlite - My Shipments';
    } else if (viewType === 'all') {
        pageTitle.textContent = 'All Shipments';
        document.title = 'SCMXPertlite - All Shipments';
    } else {
        // Default in case of direct URL access
        pageTitle.textContent = 'Shipment List';
    }

    // --- FUNCTION FOR DATA FETCHING (Phase 2 Integration) ---
    function fetchShipments(type) {
        let endpoint = type === 'my' ? '/api/shipments/my' : '/api/shipments/all';
        console.log(`Fetching data from: ${endpoint}`);

        // In the real application, you'd use fetch() here
        // The table is currently populated with static HTML data for demonstration.
        
        // Example of how you would dynamically add rows:
        /*
        const tableBody = document.querySelector('#shipmentTable tbody');
        tableBody.innerHTML = ''; // Clear existing rows
        
        // Example API call:
        fetch(endpoint, {
            headers: { 'Authorization': 'Bearer ' + localStorage.getItem('authToken') }
        })
        .then(response => response.json())
        .then(shipments => {
            shipments.forEach(shipment => {
                const row = tableBody.insertRow();
                // Populate cells using shipment data...
            });
        });
        */
    }

    // Trigger data fetch based on the view
    fetchShipments(viewType);
    
    // --- Navigation Active State (Optional but good UX) ---
    const navItem = document.getElementById(`nav${viewType === 'my' ? 'MyShipments' : 'AllShipments'}`);
    if (navItem) {
        navItem.classList.add('active');
    }
});