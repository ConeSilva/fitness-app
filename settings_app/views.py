from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.urls import reverse
from .models import AppSettings
from stats.models import WorkoutSession
from workout.models import UserProfile
import json
from datetime import time as datetime_time

def settings_view(request):
    """
    Display settings page
    """
    settings = AppSettings.get_settings()

    if isinstance(settings.reminder_time, str):
        reminder_time_str = settings.reminder_time
    else:
        reminder_time_str = settings.reminder_time.strftime('%H:%M:%S')
    
    # Parse for display
    hour_24, minute, _ = map(int, reminder_time_str.split(':'))
    
    # Convert to 12 hour
    if hour_24 == 0:
        hour_12 = 12
        period = 'AM'
    elif hour_24 < 12:
        hour_12 = hour_24
        period = 'AM'
    elif hour_24 == 12:
        hour_12 = 12
        period = 'PM'
    else:
        hour_12 = hour_24 - 12
        period = 'PM'
    
    display_time = f"{hour_12:02d}:{minute:02d} {period}"

    context = {
        'reminders_enabled': settings.reminders_enabled,
        'reminder_time': reminder_time_str,
        'reminder_hour': hour_12,
        'reminder_minute': minute,
        'reminder_period': period,
        'display_time': display_time,
    }
    return render(request, 'settings.html', context)


@require_POST
def toggle_reminders_view(request):
    """
    Toggle reminders on/off
    """
    try:
        data = json.loads(request.body)
        enabled = data.get('enabled', False)
        
        settings = AppSettings.get_settings()
        settings.reminders_enabled = enabled
        settings.save()
        
        return JsonResponse({'status': 'success', 'enabled': enabled})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@require_POST
def update_reminder_time_view(request):
    """
    Update reminder time
    """
    try:
        data = json.loads(request.body)
        time_str = data.get('time', '09:00:00')
        
        # Parse time string
        hour, minute, second = map(int, time_str.split(':'))
        reminder_time = datetime_time(hour, minute, second)
        
        settings = AppSettings.get_settings()
        settings.reminder_time = reminder_time
        settings.save()
        
        return JsonResponse({'status': 'success', 'time': time_str})
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

@require_POST
def delete_all_data_view(request):
    """
    Delete all user statistics and workout sessions
    """
    try:
        # Delete all workout sessions
        deleted_sessions = WorkoutSession.objects.all().delete()[0]
        
        # Delete the user profile
        AppSettings.objects.all().delete()[0]
        profile_deleted = UserProfile.objects.all().delete()[0]
        
        # Clear session data
        request.session.flush()
        
        return JsonResponse({
            'status': 'success',
            'deleted_sessions': deleted_sessions,
            'deleted_profile': profile_deleted,
            'redirect_url': reverse('set_group')
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)
    
@require_POST
def reset_group_view(request):
    """
    Delete user group to allow swapping
    """
    try:
        # Delete the user profile
        profile_deleted = UserProfile.objects.all().delete()[0]
        
        return JsonResponse({
            'status': 'success',
            'deleted_profile': profile_deleted,
            'redirect_url': reverse('set_group')
        })
    except Exception as e:
        return JsonResponse({
            'status': 'error',
            'message': str(e)
        }, status=400)