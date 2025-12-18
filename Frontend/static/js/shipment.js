document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('shipmentForm');

    form.addEventListener('submit', function(e) {
        e.preventDefault();

        // --- Data Collection ---
        const shipmentData = {
            shipmentNumber: document.getElementById('shipmentNumber').value,
            containerNumber: document.getElementById('containerNumber').value,
            routeDetails: document.getElementById('routeDetails').value,
            goodsType: document.getElementById('goodsType').value,
            device: document.getElementById('device').value,
            expectedDeliveryDate: document.getElementById('expectedDeliveryDate').value,
            poNumber: document.getElementById('poNumber').value,
            deliveryNumber: document.getElementById('deliveryNumber').value,
            ndcNumber: document.getElementById('ndcNumber').value,
            batchId: document.getElementById('batchId').value,
            serialNumber: document.getElementById('serialNumber').value,
            shipmentDescription: document.getElementById('shipmentDescription').value,
        };

        // Simple check to ensure all required fields are filled (browser validation handles most)
        if (!shipmentData.shipmentNumber || !shipmentData.routeDetails || !shipmentData.device) {
             alert('Please fill all required fields before creating the shipment.');
             return;
        }

        // --- BACKEND INTEGRATION POINT (Phase 2) ---
        // Here we would use the fetch API to send a POST request to your backend:
        /*
        fetch('/api/shipments/create', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                // 'Authorization': 'Bearer ' + localStorage.getItem('authToken') 
            },
            body: JSON.stringify(shipmentData)
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('Shipment Created Successfully! ID: ' + data.shipmentId);
                form.reset(); // Clear the form on success
                // Redirect user: window.location.href = 'dashboard-user.html'; 
            } else {
                alert('Error creating shipment: ' + data.message);
            }
        })
        .catch(error => {
            console.error('API Error:', error);
            alert('A network error occurred. Please try again.');
        });
        */

        // TEMPORARY DEMO
        console.log('Shipment Data Ready to Send:', shipmentData);
        alert('Shipment creation simulated! Data logged to console.');
        form.reset();
    });
});