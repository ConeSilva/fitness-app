window.APP = window.APP || {};
APP.clock = APP.clock || {};

APP.clock.currentHour = 12;
APP.clock.currentMinute = 0;
APP.clock.currentPeriod = 'AM';
APP.clock.clockMode = 'hour';

// Initialize clock markers
function initializeClocks() {
    createHourMarkers();
    createMinuteMarkers();
}

function createHourMarkers() {
    const markerGroup = document.getElementById('hourMarkers');
    markerGroup.innerHTML = '';
    
    for (let i = 1; i <= 12; i++) {
        const angle = (i * 30 - 90) * (Math.PI / 180);
        const x = 150 + 110 * Math.cos(angle);
        const y = 150 + 110 * Math.sin(angle);
        
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.setAttribute('class', 'clock-number');
        g.style.cursor = 'pointer';
        g.onclick = () => selectHour(i);
        
        const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', x);
        circle.setAttribute('cy', y);
        circle.setAttribute('r', '20');
        circle.setAttribute('fill', 'transparent');
        
        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.setAttribute('x', x);
        text.setAttribute('y', y);
        text.setAttribute('text-anchor', 'middle');
        text.setAttribute('dominant-baseline', 'middle');
        text.setAttribute('font-size', '18');
        text.setAttribute('font-weight', '500');
        text.setAttribute('fill', '#333');
        text.textContent = i;
        
        g.appendChild(circle);
        g.appendChild(text);
        markerGroup.appendChild(g);
    }
}

function createMinuteMarkers() {
    const markerGroup = document.getElementById('minuteMarkers');
    markerGroup.innerHTML = '';
    
    for (let i = 0; i < 60; i += 5) {
        const angle = (i * 6 - 90) * (Math.PI / 180);
        const x = 150 + 110 * Math.cos(angle);
        const y = 150 + 110 * Math.sin(angle);
        
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.setAttribute('class', 'clock-number');
        g.style.cursor = 'pointer';
        g.onclick = () => selectMinute(i);
        
        const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', x);
        circle.setAttribute('cy', y);
        circle.setAttribute('r', '20');
        circle.setAttribute('fill', 'transparent');
        
        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.setAttribute('x', x);
        text.setAttribute('y', y);
        text.setAttribute('text-anchor', 'middle');
        text.setAttribute('dominant-baseline', 'middle');
        text.setAttribute('font-size', '16');
        text.setAttribute('font-weight', '500');
        text.setAttribute('fill', '#333');
        text.textContent = i.toString().padStart(2, '0');
        
        g.appendChild(circle);
        g.appendChild(text);
        markerGroup.appendChild(g);
    }
}

function selectHour(hour) {
    APP.clock.currentHour = hour;
    document.getElementById('hourInput').value = hour.toString().padStart(2, '0');
    updateClockHand('hour', hour);
}

function selectMinute(minute) {
    APP.clock.currentMinute = minute;
    document.getElementById('minuteInput').value = minute.toString().padStart(2, '0');
    updateClockHand('minute', minute);
}

function updateClockHand(mode, value) {
    let angle;
    if (mode === 'hour') {
        angle = (value * 30 - 90);
    } else {
        angle = (value * 6 - 90);
    }
    
    const radians = angle * (Math.PI / 180);
    const x1 = 150 + 90 * Math.cos(radians);
    const y1 = 150 + 90 * Math.sin(radians);
    const x2 = 150 + 110 * Math.cos(radians);
    const y2 = 150 + 110 * Math.sin(radians);
    
    const hand = document.getElementById(mode + 'Hand');
    const dot = document.getElementById(mode + 'Dot');
    
    hand.setAttribute('x2', x1);
    hand.setAttribute('y2', y1);
    dot.setAttribute('cx', x2);
    dot.setAttribute('cy', y2);
}

function switchClockMode(mode) {
    APP.clock.clockMode = mode;
    
    document.getElementById('hourClock').style.display = mode === 'hour' ? 'block' : 'none';
    document.getElementById('minuteClock').style.display = mode === 'minute' ? 'block' : 'none';
    
    document.getElementById('hourModeBtn').classList.toggle('active', mode === 'hour');
    document.getElementById('minuteModeBtn').classList.toggle('active', mode === 'minute');
}

function toggleAMPM(period) {
    APP.clock.currentPeriod = period;
    document.getElementById('amBtn').classList.toggle('active', period === 'AM');
    document.getElementById('pmBtn').classList.toggle('active', period === 'PM');
}

function updateFromInput() {
    const hour = parseInt(document.getElementById('hourInput').value) || 9;
    const minute = parseInt(document.getElementById('minuteInput').value) || 0;
    
    APP.clock.currentHour = Math.max(1, Math.min(12, hour));
    APP.clock.currentMinute = Math.max(0, Math.min(59, minute));
    
    document.getElementById('hourInput').value = APP.clock.currentHour.toString().padStart(2, '0');
    document.getElementById('minuteInput').value = APP.clock.currentMinute.toString().padStart(2, '0');
    
    updateClockHand('hour', APP.clock.currentHour);
    updateClockHand('minute', APP.clock.currentMinute);
}

function openTimePicker() {
    const timePickerModal = document.getElementById('timePickerModal');
    timePickerModal.classList.add('active');
    initializeClocks();
    updateClockHand('hour', APP.clock.currentHour);
    updateClockHand('minute', APP.clock.currentMinute);
}

function closeTimePicker() {
    const timePickerModal = document.getElementById('timePickerModal');
    timePickerModal.classList.remove('active');
}

function confirmTime() {
    // Convert to 24 hour format
    let hour24 = APP.clock.currentHour;
    if (APP.clock.currentPeriod === 'PM' && APP.clock.currentHour !== 12) {
        hour24 = APP.clock.currentHour + 12;
    } else if (APP.clock.currentPeriod === 'AM' && APP.clock.currentHour === 12) {
        hour24 = 0;
    }
    
    const timeString = `${hour24.toString().padStart(2, '0')}:${APP.clock.currentMinute.toString().padStart(2, '0')}:00`;
    const displayString = `${APP.clock.currentHour.toString().padStart(2, '0')}:${APP.clock.currentMinute.toString().padStart(2, '0')} ${APP.clock.currentPeriod}`;
    
    document.getElementById('selectedTimeDisplay').textContent = displayString;
    
    // Save to server
    fetch(APP.urls.updateReminderTimeUrl, {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken,
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ time: timeString })
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            console.log('Reminder time updated to:', timeString);
        }
    })
    .catch(error => console.error('Error:', error));
    
    closeTimePicker();
}

// Initialize reminders functionality
function initializeReminders() {
    const reminderTimeSection = document.getElementById('reminderTimeSection');
    const remindersToggle = document.getElementById('remindersToggle');
    const timeDisplayBtn = document.getElementById('timeDisplayBtn');
    
    // Open time picker
    timeDisplayBtn.addEventListener('click', openTimePicker);
    
    // Reminders toggle functionality
    remindersToggle.addEventListener('change', function() {
        const enabled = this.checked;
        
        if (enabled) {
            reminderTimeSection.style.display = 'flex';
        } else {
            reminderTimeSection.style.display = 'none';
        }
        
        fetch(APP.urls.toggleReminders, {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken,
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ enabled: enabled })
        })
        .then(response => response.json())
        .then(data => {
            if (data.status === 'success') {
                if (enabled) {
                    // Check if running in PyWebView
                    if (window.pywebview && window.pywebview.api) {
                        // Use Windows notifications
                        window.pywebview.api.show_notification(
                            '¡Recordatorios activados!',
                            'Recibirás notificaciones diarias para ejercitarte'
                        );
                    } else if ('Notification' in window && Notification.permission === 'default') {
                        // Use web notifications
                        Notification.requestPermission().then(permission => {
                            if (permission === 'granted') {
                                new Notification('¡Recordatorios activados!', {
                                    body: 'Recibirás notificaciones diarias para ejercitarte',
                                    icon: '/static/icon.png'
                                });
                            }
                        });
                    }
                }
            }
        })
        .catch(error => console.error('Error:', error));
    });
}

// Initialize time from server data
function initializeTimeFromServer(hour, minute, period) {
    APP.clock.currentHour = hour;
    APP.clock.currentMinute = minute;
    APP.clock.currentPeriod = period;
    
    document.getElementById('hourInput').value = hour.toString().padStart(2, '0');
    document.getElementById('minuteInput').value = minute.toString().padStart(2, '0');
    
    // Set AM/PM buttons
    document.getElementById('amBtn').classList.toggle('active', period === 'AM');
    document.getElementById('pmBtn').classList.toggle('active', period === 'PM');
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeClocks();
    initializeReminders();
});