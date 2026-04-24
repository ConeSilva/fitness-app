from django.urls import path
from . import views

urlpatterns = [
    path('session/<int:workout_id>/', views.workout_session_view, name='workout_session'),
    path('session/<int:workout_id>/complete/', views.complete_workout_view, name='complete_workout'),
]