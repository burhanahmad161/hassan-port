from django.contrib import admin
from .models import Experience, Project

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'exp_type', 'start_date', 'currently_working']
    list_filter = ['exp_type', 'currently_working']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured', 'order']
    list_filter = ['featured']
