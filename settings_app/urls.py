from django.urls import path
from . import views

urlpatterns = [
    path('settings/', views.settings_view, name='settings'),
    path('settings/toggle-reminders/', views.toggle_reminders_view, name='toggle_reminders'),
    path('settings/update-reminder-time/', views.update_reminder_time_view, name='update_reminder_time'),
    path('delete-all-data/', views.delete_all_data_view, name='delete_all_data'),
    path('change-group/', views.reset_group_view, name='reset_group'),
]