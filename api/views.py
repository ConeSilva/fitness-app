from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .serializers import (
    ExerciseSerializer, 
    WorkoutSerializer, 
    WorkoutSessionSerializer,
    UserProfileSerializer,
    AppSettingsSerializer
)
from exercises.models import Exercise
from settings_app.models import AppSettings
from stats.models import WorkoutSession
from workout.models import UserProfile, Workout, WorkoutExercise

class ExerciseViewSet(viewsets.ModelViewSet):
    """
    API endpoint for exercises
    GET /api/exercises/ - List all exercises
    GET /api/exercises/{id}/ - Get single exercise
    """
    queryset = Exercise.objects.filter(is_active=True)
    serializer_class = ExerciseSerializer

class WorkoutViewSet(viewsets.ModelViewSet):
    """
    API endpoint for workouts
    GET /api/workouts/ - List all workouts
    GET /api/workouts/{id}/ - Get single workout with exercises
    """
    queryset = Workout.objects.all()
    serializer_class = WorkoutSerializer
    
    def get_queryset(self):
        """Filter workouts by target_group if provided"""
        queryset = Workout.objects.all()
        target_group = self.request.query_params.get('group', None)
        if target_group:
            queryset = queryset.filter(target_group=target_group)
        return queryset.prefetch_related('workoutexercise_set__exercise')

class WorkoutSessionViewSet(viewsets.ModelViewSet):
    """
    API endpoint for workout sessions (statistics)
    GET /api/sessions/ - List all sessions
    POST /api/sessions/ - Create new session
    """
    queryset = WorkoutSession.objects.all()
    serializer_class = WorkoutSessionSerializer
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """
        Custom endpoint: GET /api/sessions/statistics/
        Returns all statistics in one call
        """
        return Response({
            'daily_exercises': WorkoutSession.get_daily_exercises(),
            'current_streak': WorkoutSession.get_current_streak(),
            'longest_streak': WorkoutSession.get_longest_streak(),
            'total_time': WorkoutSession.get_total_time(),
            'average_time': WorkoutSession.get_average_time_per_day(),
        })

class UserProfileViewSet(viewsets.ModelViewSet):
    """
    API endpoint for user profile
    GET /api/profile/ - Get profile
    POST /api/profile/ - Create profile
    PUT /api/profile/1/ - Update profile
    DELETE /api/profile/1/ - Delete profile
    """
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    
    def list(self, request, *args, **kwargs):
        """GET /api/profile/ - Get current profile"""
        profile = UserProfile.get_current_profile()
        if profile:
            serializer = self.get_serializer(profile)
            return Response(serializer.data)
        return Response({'selected_group': None}, status=status.HTTP_404_NOT_FOUND)
    
    def create(self, request, *args, **kwargs):
        """POST /api/profile/ - Create profile"""
        group = request.data.get('selected_group')
        if group not in ['first_timer', 'elderly']:
            return Response(
                {'error': 'Invalid group'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Check if profile exists
        if UserProfile.get_current_profile():
            return Response(
                {'error': 'Profile already exists. Use PUT to update or DELETE first.'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create profile
        profile = UserProfile.objects.create(pk=1, selected_group=group)
        serializer = self.get_serializer(profile)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class AppSettingsViewSet(viewsets.ModelViewSet):
    """
    API endpoint for app settings
    """
    queryset = AppSettings.objects.all()
    serializer_class = AppSettingsSerializer
    
    @action(detail=False, methods=['get'])
    def current(self, request):
        """GET /api/settings/current/ - Get current app settings"""
        settings = AppSettings.get_settings()
        serializer = self.get_serializer(settings)
        return Response(serializer.data)