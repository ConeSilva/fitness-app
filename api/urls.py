from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ExerciseViewSet,
    WorkoutViewSet,
    WorkoutSessionViewSet,
    UserProfileViewSet,
    AppSettingsViewSet
)

router = DefaultRouter()
router.register(r'exercises', ExerciseViewSet, basename='exercise')
router.register(r'workouts', WorkoutViewSet, basename='workout')
router.register(r'sessions', WorkoutSessionViewSet, basename='session')
router.register(r'profile', UserProfileViewSet, basename='profile')
router.register(r'settings', AppSettingsViewSet, basename='settings')

urlpatterns = [
    path('api/', include(router.urls)),
]