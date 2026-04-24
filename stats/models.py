from django.db import models
from django.utils import timezone
from datetime import datetime, timedelta
from workout.models import Workout

class WorkoutSession(models.Model):
    """
    Model to track completed workout sessions
    """
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE)
    exercises_completed = models.PositiveIntegerField(default=0)
    total_duration = models.PositiveIntegerField(
        help_text="Total duration in seconds"
    )
    completed_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-completed_at']
        verbose_name = 'Workout Session'
        verbose_name_plural = 'Workout Sessions'
    
    def __str__(self):
        return f"{self.workout.name} - {self.completed_at.strftime('%Y-%m-%d %H:%M')}"
    
    @classmethod
    def get_daily_exercises(cls):
        """Get number of exercises completed today"""
        today_start = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
        sessions = cls.objects.filter(completed_at__gte=today_start)
        return sum(session.exercises_completed for session in sessions)
    
    @classmethod
    def get_current_streak(cls):
        """Calculate current consecutive days streak"""
        if not cls.objects.exists():
            return 0
        
        streak = 0
        check_date = timezone.now().date()
        
        while True:
            day_start = datetime.combine(check_date, datetime.min.time())
            day_end = datetime.combine(check_date, datetime.max.time())
            
            # Make timezone aware
            day_start = timezone.make_aware(day_start)
            day_end = timezone.make_aware(day_end)
            
            has_session = cls.objects.filter(
                completed_at__gte=day_start,
                completed_at__lte=day_end
            ).exists()
            
            if has_session:
                streak += 1
                check_date -= timedelta(days=1)
            else:
                # If today has no session yet, don't break the streak
                if check_date == timezone.now().date():
                    check_date -= timedelta(days=1)
                    continue
                break
        
        return streak
    
    @classmethod
    def get_longest_streak(cls):
        """Calculate longest consecutive days streak"""
        if not cls.objects.exists():
            return 0
        
        # Get all unique dates with sessions
        sessions = cls.objects.all().order_by('completed_at')
        dates = set(session.completed_at.date() for session in sessions)
        
        if not dates:
            return 0
        
        sorted_dates = sorted(dates)
        max_streak = 1
        current_streak = 1
        
        for i in range(1, len(sorted_dates)):
            if (sorted_dates[i] - sorted_dates[i-1]).days == 1:
                current_streak += 1
                max_streak = max(max_streak, current_streak)
            else:
                current_streak = 1
        
        return max_streak
    
    @classmethod
    def get_total_time(cls):
        """Get total exercised time formatted as hours and minutes"""
        total_seconds = sum(session.total_duration for session in cls.objects.all())
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        return f"{minutes}m"
    
    @classmethod
    def get_average_time_per_day(cls):
        """Get average exercised time per day"""
        if not cls.objects.exists():
            return "0m"
        
        # Get unique dates
        sessions = cls.objects.all()
        dates = set(session.completed_at.date() for session in sessions)
        num_days = len(dates)
        
        if num_days == 0:
            return "0m"
        
        total_seconds = sum(session.total_duration for session in sessions)
        avg_seconds = total_seconds // num_days
        
        hours = avg_seconds // 3600
        minutes = (avg_seconds % 3600) // 60
        
        if hours > 0:
            return f"{hours}h {minutes}m"
        return f"{minutes}m"