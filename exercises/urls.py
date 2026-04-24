from django.urls import path
from . import views

urlpatterns = [
    path('exercises/', views.exercises_view, name='exercises'),
    path('workout/<int:workout_id>/', views.workout_detail_view, name='workout_detail'),
    path('exercise/<int:exercise_id>/', views.exercise_detail_view, name='exercise_detail'),
]