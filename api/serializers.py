from rest_framework import serializers
from exercises.models import Exercise
from settings_app.models import AppSettings
from stats.models import WorkoutSession
from workout.models import UserProfile, Workout, WorkoutExercise

class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = '__all__'

class AppSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AppSettings
        fields = ['reminders_enabled', 'reminder_time']

class WorkoutSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkoutSession
        fields = '__all__'

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'selected_group']

class WorkoutExerciseSerializer(serializers.ModelSerializer):
    exercise = ExerciseSerializer(read_only=True)
    
    class Meta:
        model = WorkoutExercise
        fields = ['id', 'exercise', 'order']

class WorkoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workout
        fields = '__all__'

    exercises_list = WorkoutExerciseSerializer(
        source='workoutexercise_set', 
        many=True, 
        read_only=True
    )
