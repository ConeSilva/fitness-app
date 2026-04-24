from django.shortcuts import render, redirect
from workout.models import UserProfile

def set_group_view(request):
    """
    First-time group selection page
    """
    profile = UserProfile.get_current_profile()
    
    # If profile already has a group selected, redirect to exercises
    if profile and profile.selected_group:
        return redirect('exercises')
    
    if request.method == 'POST':
        selected_group = request.POST.get('selected_group')
        
        if selected_group in ['first_timer', 'elderly']:
            # Create or update profile
            if not profile:
                profile = UserProfile.objects.create(pk=1, selected_group=selected_group)
            else:
                profile.selected_group = selected_group
                profile.save()
            
            return redirect('exercises')
    
    return render(request, 'set_group.html')
