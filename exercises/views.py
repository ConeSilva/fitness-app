from django.shortcuts import render, redirect, get_object_or_404
from .models import Exercise
from workout.models import Workout, UserProfile

def exercises_view(request):
    """
    Display workouts and exercises filtered by user's selected group
    """
    # Get the current user profile
    profile = UserProfile.get_current_profile()

    if not profile or not profile.selected_group:
        return redirect('set_group')
    
    # Get workouts for the user's group
    workouts = Workout.objects.filter(
        target_group=profile.selected_group
    ).prefetch_related('exercises')
    
    # Get all active exercises
    exercises = Exercise.objects.filter(is_active=True).order_by('created_at', 'name')

# Get the next workout to start
    next_workout = None
    if workouts.exists():
        # Get the last completed workout ID
        last_workout_id = request.session.get('last_completed_workout_id')
        
        if last_workout_id:
            # Find the next workout
            try:
                last_workout = workouts.get(id=last_workout_id)
                workout_list = list(workouts)
                last_index = workout_list.index(last_workout)
                
                # Cycle to next workout
                next_index = (last_index + 1) % len(workout_list)
                next_workout = workout_list[next_index]
            except Workout.DoesNotExist:
                # If last workout doesn't exist, start from the first one
                next_workout = workouts.first()
        else:
            # If no workout has been completed yet, start from the first one
            next_workout = workouts.first()
    
    context = {
        'workouts': workouts,
        'next_workout': next_workout,
        'exercises': exercises,
        'profile': profile,
    }
    
    return render(request, 'exercises.html', context)


def workout_detail_view(request, workout_id):
    """
    Display detailed information about a specific workout
    """
    workout = get_object_or_404(Workout, id=workout_id)
    
    # Get all exercises in order using the WorkoutExercise relationship
    workout_exercises = workout.workoutexercise_set.select_related('exercise').order_by('order')
    exercises = [we.exercise for we in workout_exercises]
    
    warmup_exercises = exercises[:5]  # First 5
    main_exercises = exercises[5:25]  # Next 20 (5-24)
    cooldown_exercises = exercises[25:30]  # Last 5 (25-29)
    
    context = {
        'workout': workout,
        'warmup_exercises': warmup_exercises,
        'main_exercises': main_exercises,
        'cooldown_exercises': cooldown_exercises,
    }
    
    return render(request, 'workout_detail.html', context)


def exercise_detail_view(request, exercise_id):
    """
    Display detailed information about a specific exercise
    """
    exercise = get_object_or_404(Exercise, id=exercise_id)
    
    context = {
        'exercise': exercise,
    }
    
    return render(request, 'exercise_detail.html', context)