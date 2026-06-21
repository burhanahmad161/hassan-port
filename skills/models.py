from django.db import models

class SkillCategory(models.Model):
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Skill Categories"

    def __str__(self):
        return self.name

class Skill(models.Model):
    LEVEL_CHOICES = [
        (1, 'Beginner'),
        (2, 'Elementary'),
        (3, 'Intermediate'),
        (4, 'Advanced'),
        (5, 'Expert'),
    ]
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100)
    level = models.PositiveSmallIntegerField(choices=LEVEL_CHOICES, default=3)
    icon = models.CharField(max_length=100, blank=True, help_text="DevIcon class e.g. devicon-python-plain")

    class Meta:
        ordering = ['-level', 'name']

    def __str__(self):
        return self.name

    @property
    def level_percent(self):
        return self.level * 20
