from django.shortcuts import render
from .models import Bio
from education.models import Education
from skills.models import Skill, SkillCategory
from experience.models import Experience, Project

def index(request):
    bio = Bio.objects.first()
    educations = Education.objects.all()
    skill_categories = SkillCategory.objects.prefetch_related('skills').all()
    experiences = Experience.objects.all()
    projects = Project.objects.all()
    context = {
        'bio': bio,
        'educations': educations,
        'skill_categories': skill_categories,
        'experiences': experiences,
        'projects': projects,
    }
    return render(request, 'index.html', context)
