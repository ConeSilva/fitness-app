from django.contrib import admin
from django.utils.html import format_html
from .models import Exercise
from import_export.admin import ImportExportModelAdmin

@admin.register(Exercise)
class ExerciseAdmin(ImportExportModelAdmin):
    list_display = [
        'id',
        'selected_type',
        'name',
        'image_preview',
        'duration_display',
        'object',
        'muscle_group',
        'is_active',
    ]
    
    list_filter = [
        'is_active',
        'selected_type',
        'object',
        'muscle_group',
        'created_at'
    ]
    
    search_fields = [
        'name',
        'description',
        'object',
        'muscle_group',
    ]
    
    list_editable = [
        'is_active'
    ]
    
    readonly_fields = [
        'created_at',
        'updated_at',
        'image_preview_large'
    ]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('selected_type', 'name', 'description', 'duration')
        }),
        ('Multimedia', {
            'fields': ('image', 'image_preview_large')
        }),
        ('Details', {
            'fields': ('muscle_group','object')
        }),
        ('State', {
            'fields': ('is_active',)
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def duration_display(self, obj):
        """Display duration in readable format"""
        return obj.get_duration_formatted()
    duration_display.short_description = 'Duration'
    
    def image_preview(self, obj):
        """Small preview in list view"""
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;" />',
                obj.image.url
            )
        return '-'
    image_preview.short_description = 'Preview'
    
    def image_preview_large(self, obj):
        """Large preview in detail view"""
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 300px; max-height: 300px; border-radius: 8px;" />',
                obj.image.url
            )
        return 'No image'
    image_preview_large.short_description = 'Preview'
    
    actions = ['activate_exercises', 'deactivate_exercises']
    
    def activate_exercises(self, request, queryset):
        """Bulk activate exercises"""
        count = queryset.update(is_active=True)
        self.message_user(request, f'{count} activated selected exercise(s).')
    activate_exercises.short_description = 'Activate selected exercises'
    
    def deactivate_exercises(self, request, queryset):
        """Bulk deactivate exercises"""
        count = queryset.update(is_active=False)
        self.message_user(request, f'{count} deactivated selected exercise(s).')
    deactivate_exercises.short_description = 'Deactivate selected exercises'