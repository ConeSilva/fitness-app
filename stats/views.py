from django.shortcuts import render
from .models import WorkoutSession

def statistics_view(request):
    """
    Display user statistics including daily progress, streaks, and time stats
    """
    # Get daily exercises completed
    daily_exercises = WorkoutSession.get_daily_exercises()
    
    # Calculate speedometer needle angle and offset
    max_exercises = 30
    progress_ratio = min(daily_exercises / max_exercises, 1.0)  # Cap at 1.0
    needle_angle = -90 + (progress_ratio * 180)  # from -90 to 90
    
    # Calculate stroke-dashoffset for arc (283 is the arc length)
    arc_length = 283
    speedometer_offset = arc_length - (progress_ratio * arc_length)
    
    # Get statistics
    current_streak = WorkoutSession.get_current_streak()
    longest_streak = WorkoutSession.get_longest_streak()
    total_time = WorkoutSession.get_total_time()
    average_time = WorkoutSession.get_average_time_per_day()
    
    context = {
        'daily_exercises': daily_exercises,
        'needle_angle': needle_angle,
        'speedometer_offset': speedometer_offset,
        'current_streak': current_streak,
        'longest_streak': longest_streak,
        'total_time': total_time,
        'average_time': average_time,
    }
    
    return render(request, 'statistics.html', context)