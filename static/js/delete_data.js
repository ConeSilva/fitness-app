window.APP = window.APP || {};
APP.deleteBtn = APP.deleteBtn || {};

APP.deleteBtn.deleteHoldTimer = null;
APP.deleteBtn.deleteDataBtn = null;

// Initialize delete data button
function initializeDeleteData() {
    APP.deleteBtn.deleteDataBtn = document.getElementById('deleteDataBtnId');
    
    // Mouse/Touch events
    APP.deleteBtn.deleteDataBtn.addEventListener('mousedown', startDeleteHold);
    APP.deleteBtn.deleteDataBtn.addEventListener('mouseup', cancelDeleteHold);
    APP.deleteBtn.deleteDataBtn.addEventListener('mouseleave', cancelDeleteHold);
    
    APP.deleteBtn.deleteDataBtn.addEventListener('touchstart', startDeleteHold);
    APP.deleteBtn.deleteDataBtn.addEventListener('touchend', cancelDeleteHold);
    APP.deleteBtn.deleteDataBtn.addEventListener('touchcancel', cancelDeleteHold);
}

function startDeleteHold(e) {
    e.preventDefault();
    
    APP.deleteBtn.deleteDataBtn.classList.add('holding');
    // Hold for 1.5 seconds
    APP.deleteBtn.deleteHoldTimer = setTimeout(() => {
        openDeleteModal();
        APP.deleteBtn.deleteDataBtn.classList.remove('holding');
    }, 1500);
}

function cancelDeleteHold(e) {
    if (APP.deleteBtn.deleteHoldTimer) {
        clearTimeout(APP.deleteBtn.deleteHoldTimer);
        APP.deleteBtn.deleteHoldTimer = null;
    }
    APP.deleteBtn.deleteDataBtn.classList.remove('holding');
}

function openDeleteModal() {
    document.getElementById('deleteModal').classList.add('active');
}

function closeDeleteModal() {
    document.getElementById('deleteModal').classList.remove('active');
}

function confirmDelete() {
    // Show loading state
    const deleteBtn = event.target;
    const originalText = deleteBtn.innerHTML;
    deleteBtn.innerHTML = '<i class="bi bi-hourglass-split"></i> Eliminando...';
    deleteBtn.disabled = true;
    
    // Send delete request
    fetch(APP.urls.deleteDataUrl, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken,
            'Content-Type': 'application/json',
        }
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            // Show success
            deleteBtn.innerHTML = '<i class="bi bi-check-circle-fill"></i> Eliminado';
            deleteBtn.style.background = '#28a745';
            
            // Redirect after short delay
            setTimeout(() => {
                window.location.href = data.redirect_url || '/ejercicios/';
            }, 500);
        } else {
            alert('Error al eliminar datos. Por favor intenta de nuevo.');
            deleteBtn.innerHTML = originalText;
            deleteBtn.disabled = false;
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('Error al eliminar datos. Por favor intenta de nuevo.');
        deleteBtn.innerHTML = originalText;
        deleteBtn.disabled = false;
    });
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initializeDeleteData);