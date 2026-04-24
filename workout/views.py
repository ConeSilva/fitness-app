from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Workout
from stats.models import WorkoutSession
import json

def workout_session_view(request, workout_id):
    """
    Start a workout session
    """
    workout = get_object_or_404(Workout, id=workout_id)
    
    # Get all exercises in order
    workout_exercises = workout.workoutexercise_set.select_related('exercise').order_by('order')
    
    # Prepare exercise data for JavaScript
    exercises_data = []
    for we in workout_exercises:
        ex = we.exercise
        exercises_data.append({
            'id': ex.id,
            'name': ex.name,
            'description': ex.description,
            'duration': ex.duration,
            'image': ex.image.url if ex.image else None,
            'object': ex.object if ex.object else None,
        })
    
    context = {
        'workout': workout,
        'exercises_json': json.dumps(exercises_data),
    }
    
    return render(request, 'workout_session.html', context)


def complete_workout_view(request, workout_id):
    """
    Mark a workout as completed and save to session
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            workout = get_object_or_404(Workout, id=workout_id)
            
            # Create workout session record
            WorkoutSession.objects.create(
                workout=workout,
                exercises_completed=data.get('exercises_completed', 0),
                total_duration=data.get('total_duration', 0)
            )
            
            # Save the completed workout ID to session for cycling
            request.session['last_completed_workout_id'] = workout_id
            
            return JsonResponse({'status': 'success'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    
    return JsonResponse({'status': 'error'}, status=400)