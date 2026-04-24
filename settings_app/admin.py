from django.contrib import admin
from .models import AppSettings

@admin.register(AppSettings)
class AppSettingsAdmin(admin.ModelAdmin):
    list_display = ['id', 'reminders_enabled', 'reminder_time']
    