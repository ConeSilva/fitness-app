from django.contrib import admin
from .models import UserProfile, Workout, WorkoutExercise
from import_export.admin import ImportExportModelAdmin

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = [
        'id',
        'selected_group',
        'created_at',
        'updated_at'
    ]
    
    list_filter = ['selected_group']
    
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Group Config', {
            'fields': ('selected_group',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    


class WorkoutExerciseInline(admin.TabularInline):
    """Inline for adding and ordering exercises within a workout"""
    model = WorkoutExercise
    extra = 1
    fields = ['order', 'exercise', 'exercise_duration']
    readonly_fields = ['exercise_duration']
    ordering = ['order']
    
    def exercise_duration(self, obj):
        """Show the exercise duration for reference"""
        if obj.exercise:
            return obj.exercise.get_duration_formatted()
        return '-'
    exercise_duration.short_description = 'Duration'


@admin.register(Workout)
class WorkoutAdmin(ImportExportModelAdmin):
    list_display = [
        'name',
        'target_group',
        'exercise_count',
        'rest_duration_display',
        'total_duration_display'
    ]
    
    list_filter = ['target_group']
    
    search_fields = ['name']
    
    inlines = [WorkoutExerciseInline]
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'target_group')
        }),
        ('Config', {
            'fields': ('rest_duration',),
            'description': 'Rest time between exercises'
        }),
    )
    
    def exercise_count(self, obj):
        """Display number of exercises"""
        return obj.get_exercise_count()
    exercise_count.short_description = 'Amount of exercises'
    
    def rest_duration_display(self, obj):
        """Display rest duration in readable format"""
        minutes = obj.rest_duration // 60
        seconds = obj.rest_duration % 60
        if minutes > 0:
            return f"{minutes}min {seconds}s"
        return f"{seconds}s"
    rest_duration_display.short_description = 'Rest'
    
    def total_duration_display(self, obj):
        """Display total workout duration"""
        total = obj.get_total_duration()
        minutes = total // 60
        seconds = total % 60
        return f"{minutes}min {seconds}s"
    total_duration_display.short_description = 'Total Duration Display'


@admin.register(WorkoutExercise)
class WorkoutExerciseAdmin(ImportExportModelAdmin):
    """Admin for managing workout exercises directly if needed"""
    list_display = ['workout', 'order', 'exercise', 'exercise_duration']
    list_filter = ['workout']
    ordering = ['workout', 'order']
    
    def exercise_duration(self, obj):
        return obj.exercise.get_duration_formatted()
    exercise_duration.short_description = 'Duration'