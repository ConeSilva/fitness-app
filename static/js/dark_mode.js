function initializeDarkMode() {
    const darkModeToggle = document.getElementById('darkModeToggle');
    
    // Check current dark mode state
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    
    // Set toggle to match current state
    if (darkModeToggle) {
        darkModeToggle.checked = isDarkMode;
    }
    
    // Toggle
    if (darkModeToggle) {
        darkModeToggle.addEventListener('change', function() {
            const enabled = this.checked;
            
            if (enabled) {
                document.documentElement.classList.add('dark-mode');
                localStorage.setItem('darkMode', 'true');
            } else {
                document.documentElement.classList.remove('dark-mode');
                localStorage.setItem('darkMode', 'false');
            }
        });
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initializeDarkMode);