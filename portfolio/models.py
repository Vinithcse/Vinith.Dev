from django.db import models
from django.utils.text import slugify


class Project(models.Model):
    class Status(models.TextChoices):
        COMPLETED = "completed", "Completed"
        IN_PROGRESS = "in_progress", "In progress"
        NOT_SPECIFIED = "not_specified", "Status not specified"

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    summary = models.CharField(max_length=220)
    description = models.TextField()
    technologies = models.CharField(
        max_length=240,
        help_text="Comma-separated names, for example: Django, Python, HTML",
    )
    status = models.CharField(max_length=20, choices=Status.choices)
    repository_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["sort_order", "-updated_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "project"
            candidate = base_slug
            suffix = 2
            while Project.objects.exclude(pk=self.pk).filter(slug=candidate).exists():
                candidate = f"{base_slug}-{suffix}"
                suffix += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    @property
    def technology_list(self):
        return [item.strip() for item in self.technologies.split(",") if item.strip()]


class Service(models.Model):
    title = models.CharField(max_length=100)
    summary = models.CharField(max_length=220)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "title"]
        verbose_name_plural = "services"

    def __str__(self):
        return self.title


class Skill(models.Model):
    class Category(models.TextChoices):
        LANGUAGE = "language", "Languages"
        WEB = "web", "Web development"
        TOOLS = "tools", "Tools"

    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=Category.choices)
    note = models.CharField(max_length=140, blank=True)
    is_featured = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    class Kind(models.TextChoices):
        EDUCATION = "education", "Education"
        INTERNSHIP = "internship", "Internship"
        CERTIFICATION = "certification", "Certification"
        EXPERIENCE = "experience", "Experience"

    title = models.CharField(max_length=140)
    organization = models.CharField(max_length=140)
    kind = models.CharField(max_length=20, choices=Kind.choices)
    period_label = models.CharField(
        max_length=80,
        blank=True,
        help_text="Use the supplied date or duration; leave blank if unknown.",
    )
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "title"]
        verbose_name_plural = "experience and credentials"

    def __str__(self):
        return f"{self.title} — {self.organization}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    subject = models.CharField(max_length=150)
    message = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
