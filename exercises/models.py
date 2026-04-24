from django.db import models
from django.core.validators import MinValueValidator

class Exercise(models.Model):
    """
    Model representing an individual exercise
    """
    TYPE_CHOICES = [
        ('warmup_cooldown', 'Calentamiento/Enfriamiento'),
        ('main_set','Principal')
    ]

    selected_type = models.CharField(
        max_length=20,
        choices=TYPE_CHOICES,
        default='main_set'
    )

    name = models.CharField(max_length=200, unique=True)
    
    image = models.ImageField(
        upload_to='exercises/',
        blank=True,
        null=True,
        help_text="Image or GIF of the exercise"
    )

    description = models.TextField(blank=True)

    duration = models.PositiveIntegerField(
        help_text="Duration in seconds",
        validators=[MinValueValidator(1)]
    )

    object = models.CharField(
        max_length=100,
        blank=True,
        help_text="Object to use if any (e.g., 'Silla', 'Pared', 'Palo')"
    )
    
    muscle_group = models.CharField(
        max_length=100,
        blank=True,
        help_text="Primary muscle group targeted (e.g., 'Pecho', 'Piernas', 'Espalda')"
    )
    
    is_active = models.BooleanField(
        default=True,
        help_text="Whether this exercise is currently available"
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['id']
        verbose_name = 'Exercise'
        verbose_name_plural = 'Exercises'
    
    def __str__(self):
        return self.name
    
    def get_duration_formatted(self):
        """Returns duration in MM:SS format"""
        minutes = self.duration // 60
        seconds = self.duration % 60
        return f"{minutes:02d}:{seconds:02d}"