"""
Run this after first deployment to populate the database with sample data:
  python seed_data.py
Or via Django shell:
  python manage.py shell < seed_data.py
"""
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio.settings')
django.setup()

from django.contrib.auth.models import User
from bio.models import Bio
from education.models import Education
from skills.models import Skill, SkillCategory
from experience.models import Experience, Project
from datetime import date

# Superuser
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superuser created: admin / admin123")

# Bio
bio, created = Bio.objects.get_or_create(name="Muhammad Ali", defaults=dict(
    job_title="Full Stack Developer",
    description="I'm a passionate Full Stack Developer with expertise in building scalable web applications. I love transforming complex problems into elegant, user-friendly solutions. Currently pursuing BS Computer Science.",
    email="ali@example.com", phone="+92 300 1234567", location="Lahore, Pakistan",
    github="https://github.com/", linkedin="https://linkedin.com/in/",
))
print(f"Bio: {'created' if created else 'already exists'}")

# Education
for deg, inst, fos, sy, ey, cs, gpa, desc in [
    ("Bachelor of Science in Computer Science", "FAST NUCES", "Computer Science", 2022, None, True, "3.6", "Coursework covers Data Structures, Algorithms, Web Technologies, and Databases."),
    ("Intermediate (Pre-Engineering)", "Punjab College", "", 2020, 2022, False, "90%", ""),
    ("Matriculation", "City Grammar School", "", 2018, 2020, False, "95%", ""),
]:
    Education.objects.get_or_create(degree=deg, institution=inst, defaults=dict(field_of_study=fos, start_year=sy, end_year=ey, currently_studying=cs, gpa=gpa, description=desc))

# Skills
frontend, _ = SkillCategory.objects.get_or_create(name="Frontend", defaults=dict(order=1))
backend, _ = SkillCategory.objects.get_or_create(name="Backend", defaults=dict(order=2))
tools_cat, _ = SkillCategory.objects.get_or_create(name="Tools & DevOps", defaults=dict(order=3))
for cat, skills in [
    (frontend, [("HTML5",5,"devicon-html5-plain"),("CSS3",5,"devicon-css3-plain"),("JavaScript",4,"devicon-javascript-plain"),("React",4,"devicon-react-original"),("Next.js",4,"devicon-nextjs-plain"),("TailwindCSS",4,"devicon-tailwindcss-plain")]),
    (backend, [("Python",4,"devicon-python-plain"),("Django",4,"devicon-django-plain"),("PostgreSQL",3,"devicon-postgresql-plain"),("SQLite",4,"")]),
    (tools_cat, [("Git",4,"devicon-git-plain"),("GitHub",4,"devicon-github-original"),("VS Code",5,"devicon-vscode-plain"),("Linux",3,"devicon-linux-plain")]),
]:
    for name, lvl, icon in skills:
        Skill.objects.get_or_create(name=name, defaults=dict(category=cat, level=lvl, icon=icon))

# Experience
Experience.objects.get_or_create(title="Django Web Developer (Intern)", organization="TechVentures PK", defaults=dict(exp_type='work', start_date=date(2025,6,1), end_date=date(2025,8,31), currently_working=False, description="Developed REST APIs using Django. Collaborated in an Agile team to deliver client projects.", location="Lahore"))
Experience.objects.get_or_create(title="Web Technologies Teaching Assistant", organization="FAST NUCES", defaults=dict(exp_type='academic', start_date=date(2024,9,1), currently_working=True, description="Assist students with Django, HTML/CSS, and JavaScript. Conduct weekly lab sessions.", location="Lahore"))

# Projects
for t, d, tech, feat in [
    ("Portfolio Website", "Dynamic personal portfolio built with Django MVT, database-driven content, responsive design.", "Django, Python, SQLite, HTML5, CSS3, JavaScript", True),
    ("E-Commerce Platform", "Full-featured store with product management, cart, orders, and payment integration.", "Django, PostgreSQL, Stripe, Bootstrap", False),
    ("Task Manager App", "React-based productivity app with kanban boards, priority tags, persistence.", "React, TypeScript, TailwindCSS", False),
    ("Student Result Portal", "Web portal for managing academic results with role-based access.", "Django, SQLite, HTML, CSS", False),
]:
    Project.objects.get_or_create(title=t, defaults=dict(description=d, tech_stack=tech, featured=feat))

print("Seed complete!")
