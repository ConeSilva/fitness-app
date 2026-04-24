let currentExerciseIndex = 0;
let exerciseTimer = null;
let restTimer = null;
let currentExerciseDuration = 0;
let timeRemaining = 0;
let totalWorkoutDuration = 0;
let workoutStartTime = null;

// Initialize workout
function initWorkout() {
    if (APP.workout.exercises.length === 0) {
        alert('No hay ejercicios en esta rutina');
        window.location.href = APP.workout.exercisesUrl;
        return;
    }
    
    document.getElementById('totalExercises').textContent = APP.workout.exercises.length;
    workoutStartTime = Date.now();
    loadExercise(0);
}

// Load exercise
function loadExercise(index) {
    if (index >= APP.workout.exercises.length) {
        completeWorkout();
        return;
    }
    
    currentExerciseIndex = index;
    const exercise = APP.workout.exercises[index];
    
    // Update UI
    document.getElementById('exerciseName').textContent = exercise.name;
    document.getElementById('exerciseDescription').textContent = exercise.description;
    document.getElementById('currentExerciseNum').textContent = index + 1;
    
    // Update image
    if (exercise.image) {
        document.getElementById('exerciseImage').src = exercise.image;
        document.getElementById('exerciseImage').style.display = 'block';
        document.getElementById('exerciseImagePlaceholder').style.display = 'none';
    } else {
        document.getElementById('exerciseImage').style.display = 'none';
        document.getElementById('exerciseImagePlaceholder').style.display = 'flex';
    }
    
    // Update object
    if (exercise.object) {
        document.getElementById('equipmentText').textContent = exercise.object;
    } else {
        document.getElementById('equipmentText').textContent = 'Sin objetos';
    }
    
    // Start timer
    currentExerciseDuration = exercise.duration;
    timeRemaining = exercise.duration;
    startExerciseTimer();
}

// Start timer function
function startExerciseTimer() {
    clearInterval(exerciseTimer);
    updateTimerDisplay();
    updateProgressBar();
    
    exerciseTimer = setInterval(() => {
        timeRemaining--;
        updateTimerDisplay();
        updateProgressBar();
        
        if (timeRemaining <= 0) {
            clearInterval(exerciseTimer);
            nextExercise();
        }
    }, 1000);
}

// Update timer display
function updateTimerDisplay() {
    const minutes = Math.floor(timeRemaining / 60);
    const seconds = timeRemaining % 60;
    document.getElementById('timerDisplay').textContent = 
        `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
}

// Update progress bar
function updateProgressBar() {
    const progress = ((currentExerciseDuration - timeRemaining) / currentExerciseDuration) * 100;
    document.getElementById('progressBar').style.width = progress + '%';
}

// Next exercise
function nextExercise() {
    clearInterval(exerciseTimer);
    
    // Check if there are more exercises
    if (currentExerciseIndex < APP.workout.exercises.length - 1) {
        showRestScreen();
    } else {
        completeWorkout();
    }
}

// Show rest screen
function showRestScreen() {
    const nextExercise = APP.workout.exercises[currentExerciseIndex + 1];
    document.getElementById('nextExerciseName').textContent = nextExercise.name;
    document.getElementById('restTimer').textContent = APP.workout.restDuration;
    document.getElementById('restScreen').style.display = 'flex';
    
    let restTimeRemaining = APP.workout.restDuration;
    
    restTimer = setInterval(() => {
        restTimeRemaining--;
        document.getElementById('restTimer').textContent = restTimeRemaining;
        
        if (restTimeRemaining <= 0) {
            clearInterval(restTimer);
            hideRestScreen();
            loadExercise(currentExerciseIndex + 1);
        }
    }, 1000);
}

// Hide rest screen
function hideRestScreen() {
    clearInterval(restTimer);
    document.getElementById('restScreen').style.display = 'none';
}

// Skip rest
function skipRest() {
    hideRestScreen();
    loadExercise(currentExerciseIndex + 1);
}

// Complete workout
function completeWorkout() {
    clearInterval(exerciseTimer);
    document.getElementById('workoutScreen').style.display = 'none';
    document.getElementById('completionScreen').style.display = 'flex';

    // Calculate total workout duration
    const workoutEndTime = Date.now();
    const durationInSeconds = Math.floor((workoutEndTime - workoutStartTime) / 1000);
    
    // Save workout completion to database
    fetch(APP.workout.completeWorkoutUrl, {
        method: 'POST',
        headers: {
            'X-CSRFToken': APP.workout.csrfToken,
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            exercises_completed: APP.workout.exercises.length,
            total_duration: durationInSeconds
        })
    }).catch(err => console.error('Error saving workout completion:', err));
}

// Exit workout
function exitWorkout() {
    if (confirm('¿Estás seguro que quieres salir del entrenamiento?')) {
        clearInterval(exerciseTimer);
        clearInterval(restTimer);
        window.location.href = APP.workout.exercisesUrl;
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initWorkout);