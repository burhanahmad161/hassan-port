from django.db import models

class Experience(models.Model):
    TYPE_CHOICES = [
        ('work', 'Work'),
        ('academic', 'Academic'),
        ('volunteer', 'Volunteer'),
    ]
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    exp_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='work')
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    currently_working = models.BooleanField(default=False)
    description = models.TextField()
    location = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.title} at {self.organization}"

    @property
    def duration(self):
        end = "Present" if self.currently_working else self.end_date.strftime("%b %Y")
        return f"{self.start_date.strftime('%b %Y')} – {end}"

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack = models.CharField(max_length=300, help_text="Comma-separated e.g. React, Django, PostgreSQL")
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', '-id']

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(',') if t.strip()]
