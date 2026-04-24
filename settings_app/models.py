from django.db import models

class AppSettings(models.Model):
    """
    App-wide settings
    """
    reminders_enabled = models.BooleanField(default=False)
    reminder_time = models.TimeField(default='00:00:00')
    
    class Meta:
        verbose_name = 'App Settings'
        verbose_name_plural = 'App Settings'
    
    def __str__(self):
        return "App Settings"
    
    @classmethod
    def get_settings(cls):
        """Get or create the settings instance"""
        settings, created = cls.objects.get_or_create(pk=1)
        return settings