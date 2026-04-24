// Toggle advanced options dropdown
function toggleAdvancedOptions() {
    const content = document.getElementById('advancedOptionsContent');
    const icon = document.getElementById('advancedIcon');
    
    content.classList.toggle('open');
    icon.classList.toggle('rotated');
}

// Change group button (non-functional for now)
function initializeAdvancedOptions() {
    const changeGroupBtn = document.getElementById('changeGroupBtn');
    
    if (changeGroupBtn) {
        changeGroupBtn.addEventListener('click', function() {
            // Send request
            fetch(APP.urls.changeGroupUrl, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                    'Content-Type': 'application/json',
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    // Redirect after short delay
                    setTimeout(() => {
                        window.location.href = data.redirect_url || '/set_group/';
                    }, 100);
                }   
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Error al cambiar grupo. Por favor intenta de nuevo.');
            });
        });
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initializeAdvancedOptions);