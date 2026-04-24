function openFeedbackModal() {
    document.getElementById('feedbackModal').classList.add('active');
}

function closeFeedbackModal() {
    document.getElementById('feedbackModal').classList.remove('active');
    document.getElementById('copyFeedback').textContent = '';
}

function copyEmail() {
    const emailText = document.getElementById('feedbackEmail').textContent;
    const copyIcon = document.getElementById('copyIcon');
    const copyFeedback = document.getElementById('copyFeedback');
    
    // Copy to clipboard
    navigator.clipboard.writeText(emailText).then(() => {
        copyFeedback.textContent = '✓ Email copiado al portapapeles';
        copyIcon.className = 'bi bi-clipboard-check';
        
        // Reset after 2 seconds
        setTimeout(() => {
            copyFeedback.textContent = '';
            copyIcon.className = 'bi bi-clipboard';
        }, 2000);
    }).catch(err => {
        // Error feedback
        copyFeedback.textContent = '✗ Error al copiar';
        copyFeedback.style.color = '#dc3545';
        
        setTimeout(() => {
            copyFeedback.textContent = '';
            copyFeedback.style.color = 'var(--primary-green)';
        }, 2000);
    });
}