from django.db import models
from django.core.validators import MinValueValidator
from exercises.models import Exercise

class UserProfile(models.Model):
    """
    Model representing user profile/group selection
    """
    GROUP_CHOICES = [
        ('first_timer', 'Principiante'),
        ('elderly', 'Adulto Mayor'),
    ]
    
    selected_group = models.CharField(
        max_length=20,
        choices=GROUP_CHOICES,
        default='first_timer'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'User Profile'
        verbose_name_plural = 'User Profiles'
    
    def __str__(self):
        return f"Profile - {self.get_selected_group_display()}"
    
    @classmethod
    def get_current_profile(cls):
        """Get the single user profile"""
        try:
            return cls.objects.get(pk=1)
        except cls.DoesNotExist:
            return None

class Workout(models.Model):
    """
    Model representing a workout routine
    """
    name = models.CharField(max_length=40)
    target_group = models.CharField(
        max_length=20,
        choices=UserProfile.GROUP_CHOICES,
        help_text="Which user group this workout is designed for"
    )
    exercises = models.ManyToManyField(
        Exercise,
        through='WorkoutExercise',
        related_name='workouts'
    )
    rest_duration = models.PositiveIntegerField(
        help_text="Rest duration between exercises in seconds",
        validators=[MinValueValidator(0)]
    )
    
    class Meta:
        ordering = ['target_group', 'name']
        verbose_name = 'Workout'
        verbose_name_plural = 'Workouts'
    
    def __str__(self):
        return f"{self.name} ({self.get_target_group_display()})"
    
    def get_total_duration(self):
        """Calculate total workout duration including rest periods"""
        exercise_time = sum(we.exercise.duration for we in self.workoutexercise_set.all())
        rest_time = self.rest_duration * (self.workoutexercise_set.count() - 1)
        if self.workoutexercise_set.count() > 0:
          return exercise_time + rest_time  
        else:
          return 0
    
    def get_exercise_count(self):
        """Get the number of exercises in this workout"""
        return self.exercises.count()

class WorkoutExercise(models.Model):
    """
    Through model to maintain order and exercise-specific settings in workouts
    """
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE)
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        # unique_together = ['workout', 'order']
        verbose_name = 'Workout Exercise'
        verbose_name_plural = 'Workout Exercises'
    
    def __str__(self):
        return f"{self.workout.name} - {self.exercise.name} (#{self.order})"